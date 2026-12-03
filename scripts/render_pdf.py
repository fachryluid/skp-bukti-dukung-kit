"""Render laporan Bukti Dukung SKP (.md) menjadi PDF siap cetak dengan ReportLab + Pillow PII redaction."""
from __future__ import annotations

import argparse
from html import escape
from io import BytesIO
from pathlib import Path
import re
import sys
from typing import Any

from PIL import Image as PILImage, ImageDraw
from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import (
    Image as RLImage,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)
import yaml

ROOT = Path(__file__).resolve().parent.parent

FONT_CANDIDATES: list[tuple[str, str]] = [
    # Windows
    ("C:/Windows/Fonts/calibri.ttf", "C:/Windows/Fonts/calibrib.ttf"),
    ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/segoeuib.ttf"),
    ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
    # Linux (Carlito = Calibri-compatible metrics, Liberation Sans, DejaVu Sans)
    ("/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf", "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"),
    ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    # macOS
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ("/Library/Fonts/Arial.ttf", "/Library/Fonts/Arial Bold.ttf"),
]


def load_profile(profile_path: Path | None) -> dict[str, Any]:
    if profile_path is not None and profile_path.exists():
        return yaml.safe_load(profile_path.read_text(encoding="utf-8")) or {}
    primary = ROOT / "config" / "profile.yaml"
    if primary.exists():
        return yaml.safe_load(primary.read_text(encoding="utf-8")) or {}
    example = ROOT / "config" / "profile.example.yaml"
    if example.exists():
        return yaml.safe_load(example.read_text(encoding="utf-8")) or {}
    return {
        "instansi": "INSTANSI PEMERINTAH",
        "unit_kerja": "Unit Kerja",
        "tema": {
            "warna_utama": "#21485B",
            "warna_teks": "#253440",
            "warna_sekunder": "#59636B",
            "warna_header_tabel": "#EAF0F3",
            "warna_masking": "#D9DEE3",
        },
    }


def register_fonts(profile: dict[str, Any]) -> tuple[str, str]:
    custom = profile.get("font") or {}
    candidates = []
    if custom.get("regular") and custom.get("bold"):
        candidates.append((custom["regular"], custom["bold"]))
    candidates.extend(FONT_CANDIDATES)

    for regular_path, bold_path in candidates:
        if Path(regular_path).exists() and Path(bold_path).exists():
            pdfmetrics.registerFont(TTFont("SKPBody", regular_path))
            pdfmetrics.registerFont(TTFont("SKPBold", bold_path))
            pdfmetrics.registerFontFamily(
                "SKPBody",
                normal="SKPBody",
                bold="SKPBold",
                italic="SKPBody",
                boldItalic="SKPBold",
            )
            return "SKPBody", "SKPBold"

    return "Helvetica", "Helvetica-Bold"


def format_inline(text: str) -> str:
    """Konversi penanda Markdown inline (link, **bold**, *italic*, `code`) ke markup ReportLab Paragraph."""
    out = escape(text)
    out = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        r"<a href='\2' color='#21485B'><u>\1</u></a>",
        out,
    )
    out = re.sub(r"`([^`]+)`", r"<font face='Courier'>\1</font>", out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    out = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", out)
    return out


def parse_frontmatter(raw: str) -> tuple[dict[str, Any], str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", raw, flags=re.S)
    if not match:
        return {}, raw
    meta = yaml.safe_load(match.group(1)) or {}
    return meta, raw[match.end() :]


def render_redacted_image(
    src_path: Path,
    masks: list[list[float]],
    mask_hex: str,
    max_width: float,
    max_height: float,
) -> RLImage:
    """Muat gambar, terapkan masking PII permanen di memori (sumber asli tetap utuh), lalu skalakan proporsional."""
    with PILImage.open(src_path) as img:
        img = img.convert("RGB")
        w, h = img.size
        if masks:
            draw = ImageDraw.Draw(img)
            for box in masks:
                x1, y1, x2, y2 = [float(v) for v in box]
                px1 = max(0, min(w, int(round(x1 * w))))
                py1 = max(0, min(h, int(round(y1 * h))))
                px2 = max(0, min(w, int(round(x2 * w))))
                py2 = max(0, min(h, int(round(y2 * h))))
                draw.rectangle([px1, py1, px2, py2], fill=mask_hex)

        buf = BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)

    scale = min(max_width / w, max_height / h)
    draw_w = w * scale
    draw_h = h * scale
    rl_img = RLImage(buf, width=draw_w, height=draw_h)
    rl_img.hAlign = "CENTER"
    return rl_img


class NumberedCanvas(rl_canvas.Canvas):
    """Canvas dua tahap agar footer 'halaman / total' selalu akurat."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self._header_meta = kwargs.pop("header_meta")
        super().__init__(*args, **kwargs)
        self._saved_page_states: list[dict[str, Any]] = []

    def showPage(self) -> None:
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self) -> None:
        total_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_chrome(total_pages)
            super().showPage()
        super().save()

    def _draw_chrome(self, total_pages: int) -> None:
        meta = self._header_meta
        self.saveState()
        self.setFont(meta["bold_font"], 8)
        self.setFillColor(meta["primary"])
        self.drawString(56, A4[1] - 35, meta["instansi"].upper())

        self.setFont(meta["body_font"], 8)
        self.setFillColor(meta["secondary"])
        self.drawString(56, A4[1] - 47, meta["unit_kerja"])

        self.setStrokeColor(colors.HexColor("#CCD5DA"))
        self.line(56, 45, A4[0] - 56, 45)
        footer_left = f"{meta['periode_label']} | {meta['short_title']}".strip(" |")
        self.drawString(56, 32, footer_left)
        self.drawRightString(A4[0] - 56, 32, f"{self._pageNumber} / {total_pages}")
        self.restoreState()


def build_styles(body_font: str, bold_font: str, theme: dict[str, str]) -> dict[str, ParagraphStyle]:
    ink = colors.HexColor(theme.get("warna_teks", "#253440"))
    primary = colors.HexColor(theme.get("warna_utama", "#21485B"))
    secondary = colors.HexColor(theme.get("warna_sekunder", "#59636B"))
    return {
        "title": ParagraphStyle("title", fontName=bold_font, fontSize=20, leading=24, textColor=primary, spaceAfter=10),
        "subtitle": ParagraphStyle("subtitle", fontName=body_font, fontSize=9, leading=12, textColor=secondary, spaceAfter=10),
        "h2": ParagraphStyle("h2", fontName=bold_font, fontSize=12.5, leading=16, textColor=primary, spaceBefore=10, spaceAfter=6),
        "h3": ParagraphStyle("h3", fontName=bold_font, fontSize=11, leading=15, textColor=primary, spaceBefore=8, spaceAfter=5),
        "body": ParagraphStyle("body", fontName=body_font, fontSize=10.8, leading=15, spaceAfter=8, textColor=ink),
        "list": ParagraphStyle("list", fontName=body_font, fontSize=10.8, leading=15, leftIndent=14, firstLineIndent=-10, spaceAfter=5, textColor=ink),
        "caption": ParagraphStyle("caption", fontName=body_font, fontSize=9, leading=12.5, textColor=secondary, spaceAfter=9),
        "cell": ParagraphStyle("cell", fontName=body_font, fontSize=10, leading=13.5, textColor=ink),
    }


def make_table(
    headers: list[str],
    rows: list[list[str]],
    content_width: float,
    width_percents: list[float] | None,
    styles: dict[str, ParagraphStyle],
    theme: dict[str, str],
) -> Table:
    ncols = len(headers)
    if width_percents and len(width_percents) == ncols:
        total = sum(width_percents)
        col_widths = [content_width * (p / total) for p in width_percents]
    else:
        col_widths = [content_width / ncols] * ncols

    data = [[Paragraph(f"<b>{format_inline(h)}</b>", styles["cell"]) for h in headers]]
    for row in rows:
        padded = row + [""] * (ncols - len(row))
        data.append([Paragraph(format_inline(c), styles["cell"]) for c in padded[:ncols]])

    primary = colors.HexColor(theme.get("warna_utama", "#21485B"))
    header_bg = colors.HexColor(theme.get("warna_header_tabel", "#EAF0F3"))

    t = Table(data, colWidths=col_widths, repeatRows=1, hAlign="LEFT", spaceAfter=10)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), header_bg),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LINEBELOW", (0, 0), (-1, 0), 0.7, primary),
                ("LINEBELOW", (0, 1), (-1, -1), 0.35, colors.HexColor("#D9DFE2")),
            ]
        )
    )
    return t


def parse_markdown_to_story(
    body: str,
    meta: dict[str, Any],
    md_dir: Path,
    styles: dict[str, ParagraphStyle],
    theme: dict[str, str],
    content_width: float,
) -> list[Any]:
    story: list[Any] = []
    if meta.get("judul"):
        story.append(Paragraph(format_inline(str(meta["judul"])), styles["title"]))
    if meta.get("subtitle"):
        story.append(Paragraph(format_inline(str(meta["subtitle"])), styles["subtitle"]))
    elif meta.get("periode_label"):
        story.append(Paragraph(f"BUKTI DUKUNG SKP • {escape(str(meta['periode_label']).upper())}", styles["subtitle"]))

    lines = body.splitlines()
    i = 0
    pending_widths: list[float] | None = None
    mask_hex = theme.get("warna_masking", "#D9DEE3")

    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Pagebreak
        if stripped in ("<!-- pagebreak -->", "\\newpage"):
            story.append(PageBreak())
            i += 1
            continue

        # Widths hint untuk tabel berikutnya
        w_match = re.fullmatch(r"<!--\s*widths:\s*([0-9.,\s]+)\s*-->", stripped)
        if w_match:
            pending_widths = [float(x.strip()) for x in w_match.group(1).split(",") if x.strip()]
            i += 1
            continue

        # Blok bukti :::evidence ... :::
        if stripped == ":::evidence":
            block_lines: list[str] = []
            i += 1
            while i < len(lines) and lines[i].strip() != ":::":
                block_lines.append(lines[i])
                i += 1
            i += 1  # lewati :::
            ev = yaml.safe_load("\n".join(block_lines)) or {}
            src_rel = ev.get("src")
            if not src_rel:
                raise ValueError("Blok :::evidence wajib memiliki field 'src'.")
            src_path = (md_dir / src_rel).resolve()
            if not src_path.exists():
                raise FileNotFoundError(f"File gambar bukti tidak ditemukan: {src_path}")
            masks = ev.get("masks") or []
            max_h = float(ev.get("max_height", 370))
            rl_img = render_redacted_image(src_path, masks, mask_hex, content_width, max_h)
            group: list[Any] = [rl_img]
            if ev.get("caption"):
                group.extend([Spacer(1, 6), Paragraph(format_inline(str(ev["caption"])), styles["caption"])])
            else:
                group.append(Spacer(1, 8))
            story.append(KeepTogether(group))
            continue

        # Headings
        if stripped.startswith("# "):
            story.append(Paragraph(format_inline(stripped[2:].strip()), styles["title"]))
            i += 1
            continue
        if stripped.startswith("## "):
            story.append(Paragraph(format_inline(stripped[3:].strip()), styles["h2"]))
            i += 1
            continue
        if stripped.startswith("### "):
            story.append(Paragraph(format_inline(stripped[4:].strip()), styles["h3"]))
            i += 1
            continue

        # Blockquote -> caption/catatan
        if stripped.startswith("> "):
            q_lines: list[str] = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                q_lines.append(lines[i].strip()[2:].strip())
                i += 1
            story.append(Paragraph(format_inline(" ".join(q_lines)), styles["caption"]))
            continue

        # Tabel Markdown
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i + 1]):
            header_cells = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2  # lewati header dan separator
            table_rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row_cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                table_rows.append(row_cells)
                i += 1
            story.append(make_table(header_cells, table_rows, content_width, pending_widths, styles, theme))
            pending_widths = None
            continue

        # Daftar bullet atau bernomor
        if re.match(r"^([-*]|\d+\.)\s+", stripped):
            while i < len(lines) and re.match(r"^([-*]|\d+\.)\s+", lines[i].strip()):
                item_raw = lines[i].strip()
                m_num = re.match(r"^(\d+\.)\s+(.*)", item_raw)
                if m_num:
                    bullet_text = f"{m_num.group(1)} {format_inline(m_num.group(2))}"
                else:
                    bullet_text = f"• {format_inline(item_raw[2:].strip())}"
                story.append(Paragraph(bullet_text, styles["list"]))
                i += 1
            continue

        # Paragraf biasa
        para_lines: list[str] = []
        while i < len(lines):
            cur = lines[i].strip()
            if (
                not cur
                or cur.startswith(("# ", "## ", "### ", "> ", "|", ":::evidence", "<!--"))
                or cur == "\\newpage"
                or re.match(r"^([-*]|\d+\.)\s+", cur)
            ):
                break
            para_lines.append(cur)
            i += 1
        story.append(Paragraph(format_inline(" ".join(para_lines)), styles["body"]))

    return story


def render_markdown_file(md_path: Path, profile: dict[str, Any]) -> Path:
    raw = md_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)

    theme = profile.get("tema") or {}
    body_font, bold_font = register_fonts(profile)
    styles = build_styles(body_font, bold_font, theme)

    margin_x = 56
    content_width = A4[0] - (margin_x * 2)
    story = parse_markdown_to_story(body, meta, md_path.parent, styles, theme, content_width)

    pdf_path = md_path.with_suffix(".pdf")
    short_title = str(meta.get("short_title") or meta.get("judul") or md_path.stem)
    periode_label = str(meta.get("periode_label") or "")

    header_meta = {
        "instansi": str(profile.get("instansi", "INSTANSI PEMERINTAH")),
        "unit_kerja": str(profile.get("unit_kerja", "Unit Kerja")),
        "periode_label": periode_label,
        "short_title": short_title,
        "body_font": body_font,
        "bold_font": bold_font,
        "primary": colors.HexColor(theme.get("warna_utama", "#21485B")),
        "secondary": colors.HexColor(theme.get("warna_sekunder", "#59636B")),
    }

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        rightMargin=margin_x,
        leftMargin=margin_x,
        topMargin=68,
        bottomMargin=58,
        title=f"{short_title} - {periode_label}".strip(" -"),
        author=str(profile.get("unit_kerja", "")),
    )
    doc.build(story, canvasmaker=lambda *a, **kw: NumberedCanvas(*a, header_meta=header_meta, **kw))

    reader = PdfReader(str(pdf_path))
    lengths = [len((p.extract_text() or "").strip()) for p in reader.pages]
    print(f"OK: {pdf_path.name} -> {len(reader.pages)} halaman (teks/halaman: {lengths})")
    return pdf_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile laporan SKP Markdown (.md) menjadi PDF.")
    parser.add_argument("files", nargs="*", type=Path, help="Satu atau lebih file .md yang akan dirender.")
    parser.add_argument("--dir", type=Path, default=None, help="Render semua file .md berawalan angka di folder ini.")
    parser.add_argument("--profile", type=Path, default=None, help="Path custom profile.yaml.")
    args = parser.parse_args()

    targets: list[Path] = list(args.files)
    if args.dir is not None:
        targets.extend(sorted(p for p in args.dir.glob("*.md") if re.match(r"^\d+\s*-", p.name)))

    if not targets:
        print("Tidak ada file .md yang diberikan.", file=sys.stderr)
        return 1

    profile = load_profile(args.profile)
    for md_path in targets:
        render_markdown_file(md_path.resolve(), profile)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
