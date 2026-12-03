"""Render halaman PDF menjadi PNG di tmp/qa/ untuk pemeriksaan visual (Visual QA)."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "pdf"


def render_with_pypdfium2(pdf_path: Path, out_dir: Path, scale: float) -> list[Path]:
    import pypdfium2 as pdfium  # type: ignore

    doc = pdfium.PdfDocument(str(pdf_path))
    outputs: list[Path] = []
    for idx in range(len(doc)):
        page = doc[idx]
        bitmap = page.render(scale=scale)
        pil_img = bitmap.to_pil()
        out_file = out_dir / f"page-{idx + 1:02d}.png"
        pil_img.save(out_file)
        outputs.append(out_file)
    return outputs


def render_with_pdftoppm(pdf_path: Path, out_dir: Path, dpi: int) -> list[Path]:
    prefix = out_dir / "page"
    subprocess.run(
        ["pdftoppm", "-png", "-r", str(dpi), str(pdf_path), str(prefix)],
        check=True,
    )
    return sorted(out_dir.glob("page-*.png"))


def qa_one(pdf_path: Path, out_root: Path, dpi: int) -> None:
    out_dir = out_root / slugify(pdf_path.stem)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    try:
        images = render_with_pypdfium2(pdf_path, out_dir, scale=dpi / 72.0)
    except ImportError:
        images = render_with_pdftoppm(pdf_path, out_dir, dpi=dpi)

    reader = PdfReader(str(pdf_path))
    print(f"QA {pdf_path.name}: {len(images)} halaman dirender ke {out_dir}")
    for idx, page in enumerate(reader.pages, start=1):
        text_len = len((page.extract_text() or "").strip())
        warn = " [PERIKSA: teks sangat sedikit]" if text_len < 80 else ""
        print(f"  - page-{idx:02d}.png | {text_len} karakter{warn}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render PDF ke PNG untuk Visual QA.")
    parser.add_argument("pdfs", nargs="+", type=Path, help="File PDF yang akan diperiksa.")
    parser.add_argument("--out", type=Path, default=ROOT / "tmp" / "qa", help="Folder output PNG QA.")
    parser.add_argument("--dpi", type=int, default=144, help="Resolusi render PNG (default 144).")
    args = parser.parse_args()

    for pdf_path in args.pdfs:
        if not pdf_path.exists():
            print(f"File tidak ditemukan: {pdf_path}", file=sys.stderr)
            return 1
        qa_one(pdf_path.resolve(), args.out.resolve(), args.dpi)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
