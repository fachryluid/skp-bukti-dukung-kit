"""Cek dan siapkan lingkungan Python (.venv) secara otomatis untuk skp-bukti-dukung-kit."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV_DIR = ROOT / ".venv"
REQ_FILE = ROOT / "requirements.txt"
REQUIRED_MODULES = ("reportlab", "PIL", "pypdf", "yaml", "pypdfium2")


def venv_python() -> Path:
    if os.name == "nt":
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def check_modules(python_exe: Path | str) -> list[str]:
    code = (
        "import importlib.util, sys; "
        f"mods = {list(REQUIRED_MODULES)!r}; "
        "missing = [m for m in mods if importlib.util.find_spec(m) is None]; "
        "print(','.join(missing))"
    )
    proc = subprocess.run(
        [str(python_exe), "-c", code],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return list(REQUIRED_MODULES)
    raw = proc.stdout.strip()
    return [m for m in raw.split(",") if m] if raw else []


def main() -> int:
    parser = argparse.ArgumentParser(description="Cek/instal dependensi Python untuk Bukti Dukung SKP.")
    parser.add_argument("--check", action="store_true", help="Hanya cek kesiapan tanpa menginstal.")
    args = parser.parse_args()

    # 1. Cek .venv lokal dulu, lalu python aktif
    candidates: list[Path] = []
    vp = venv_python()
    if vp.exists():
        candidates.append(vp)
    candidates.append(Path(sys.executable))

    for exe in candidates:
        missing = check_modules(exe)
        if not missing:
            print(f"READY: {exe}")
            return 0

    if args.check:
        print(f"MISSING: {', '.join(check_modules(candidates[0]))}")
        return 1

    # 2. Buat .venv jika belum ada, lalu instal requirements.txt
    if not vp.exists():
        print(f"Membuat virtual environment di {VENV_DIR}...")
        subprocess.run([sys.executable, "-m", "venv", str(VENV_DIR)], check=True)

    print("Menginstal paket yang dibutuhkan...")
    subprocess.run([str(vp), "-m", "pip", "install", "-r", str(REQ_FILE)], check=True)

    missing_after = check_modules(vp)
    if missing_after:
        print(f"GAGAL: modul masih belum terpasang: {', '.join(missing_after)}", file=sys.stderr)
        return 1

    print(f"READY: {vp}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
