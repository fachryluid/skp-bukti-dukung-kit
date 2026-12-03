"""Inisialisasi folder bulan baru dan berkas konteks SKP berdasarkan config/rhk/<tahun>.yaml."""
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent

BULAN_ID = {
    1: "Januari",
    2: "Februari",
    3: "Maret",
    4: "April",
    5: "Mei",
    6: "Juni",
    7: "Juli",
    8: "Agustus",
    9: "September",
    10: "Oktober",
    11: "November",
    12: "Desember",
}


def load_rhk_config(year: int, rhk_path: Path | None) -> dict:
    if rhk_path is not None:
        return yaml.safe_load(rhk_path.read_text(encoding="utf-8"))
    primary = ROOT / "config" / "rhk" / f"{year}.yaml"
    if primary.exists():
        return yaml.safe_load(primary.read_text(encoding="utf-8"))
    example = ROOT / "config" / "rhk" / "2026.example.yaml"
    if example.exists():
        return yaml.safe_load(example.read_text(encoding="utf-8"))
    raise FileNotFoundError(f"Konfigurasi RHK tidak ditemukan: {primary}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Buat struktur folder bulan SKP baru.")
    parser.add_argument("--year", type=int, required=True, help="Tahun SKP, misal 2026")
    parser.add_argument("--month", type=int, required=True, choices=range(1, 13), help="Nomor bulan 1-12")
    parser.add_argument("--base-dir", type=Path, default=ROOT / "laporan", help="Folder induk laporan")
    parser.add_argument("--rhk", type=Path, default=None, help="Path custom file RHK YAML")
    args = parser.parse_args()

    rhk_cfg = load_rhk_config(args.year, args.rhk)
    rhk_list = rhk_cfg.get("rhk", [])

    year_dir = args.base_dir / str(args.year)
    month_label = f"{args.month:02d} - {BULAN_ID[args.month]}"
    month_dir = year_dir / month_label
    assets_dir = month_dir / "assets"

    year_dir.mkdir(parents=True, exist_ok=True)
    assets_dir.mkdir(parents=True, exist_ok=True)

    # Buat _context.yaml tahunan jika belum ada
    context_file = year_dir / "_context.yaml"
    if not context_file.exists():
        baseline = {}
        for item in rhk_list:
            baseline[item["id"]] = {
                "judul": item["judul"],
                "catatan_penting": [],
            }
        context_data = {
            "tahun": args.year,
            "last_completed_month": None,
            "baseline_inventaris": baseline,
            "proyek_berjalan": [],
            "reusable_evidence": {},
        }
        context_file.write_text(
            yaml.safe_dump(context_data, sort_keys=False, allow_unicode=True),
            encoding="utf-8",
        )
        print(f"Created {context_file}")

    # Buat folder aset per RHK
    for item in rhk_list:
        slug = item.get("slug") or item["id"].lower()
        (assets_dir / slug).mkdir(parents=True, exist_ok=True)

    # Buat _meta.yaml bulanan jika belum ada
    meta_file = month_dir / "_meta.yaml"
    if not meta_file.exists():
        meta_data = {
            "periode": f"{args.year}-{args.month:02d}",
            "periode_label": f"{BULAN_ID[args.month]} {args.year}",
            "status": "draf",
            "terakhir_diperbarui": str(date.today()),
            "pekerjaan": [],
            "register_bukti": [],
            "kelengkapan_kurang": [],
        }
        meta_file.write_text(
            yaml.safe_dump(meta_data, sort_keys=False, allow_unicode=True),
            encoding="utf-8",
        )
        print(f"Created {meta_file}")

    print(f"Siap: {month_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
