# SKP Bukti Dukung Kit

Asisten penyusun **Bukti Dukung SKP bulanan** berbasis AI Agent. Dirancang khusus agar **mudah dipakai siapa saja (termasuk pengguna non-teknis)** — Anda cukup **bercerita kegiatan bulan ini** dan **mengirim screenshot bukti**, lalu AI Agent akan:

- Memandu pengaturan awal (*onboarding*) lewat obrolan santai (cukup kirim screenshot tabel RHK dari e-Kinerja!).
- Mengingat konteks historis dari bulan-bulan sebelumnya secara otomatis (inventaris terakhir, proyek yang masih berjalan, koreksi angka).
- Bertanya secara proaktif jika ada informasi yang belum lengkap atau bukti yang masih kurang.
- Menulis laporan formal yang jujur sesuai bukti (*anti-halusinasi*).
- Menyamarkan data pribadi sensitif (nomor HP, chat tak terkait) secara permanen di PDF tanpa merusak screenshot asli.
- Menghasilkan PDF siap cetak dan memeriksa tata letaknya secara visual.

---

## Cara Pakai (Untuk Pengguna Non-Teknis)

> **Ingin panduan versi PDF siap baca/cetak?** Unduh atau buka langsung [Panduan Setup dan Penggunaan (PDF)](docs/Panduan-Setup-dan-Penggunaan.pdf).

Anda **tidak perlu** mengerti coding, Markdown, atau terminal. Cukup 3 langkah:

1. **Unduh folder ini** langsung lewat [tautan Download ZIP](https://github.com/fachryluid/skp-bukti-dukung-kit/archive/refs/heads/main.zip) lalu ekstrak ke komputer Anda (pastikan Python 3.10+ sudah terpasang).
2. **Buka folder ini di aplikasi AI Agent** pilihan Anda (misalnya **Antigravity**, **Claude Code**, **Codex**, atau **Cursor**).
3. **Langsung mulai mengobrol**, misalnya ketik:
   > *"Halo, saya mau mulai bikin bukti dukung SKP."*

Pada pemakaian pertama di perangkat baru, AI Agent akan otomatis:
- Menyiapkan alat pembuat PDF di belakang layar.
- Menanyakan nama instansi, unit kerja, dan daftar RHK Anda (Anda boleh cukup kirim screenshot SKP dari e-Kinerja).
- Setelah itu, setiap bulan Anda tinggal cerita dan kirim screenshot (bisa langsung paste di chat atau taruh di folder `inbox/`).

---

## Cara Kerja Memori Historis (3 Lapisan)

Agar laporan bulan Januari sampai Desember selalu nyambung tanpa membebani AI:

1. **Lapisan 1 — `laporan/<tahun>/_context.yaml` (Rolling Annual State):** Ringkasan kondisi terakhir tahun berjalan (inventaris terkini, progres proyek berjalan, koreksi penting, daftar bukti yang boleh dipakai ulang). Selalu dibaca pertama oleh AI dan diperbarui otomatis setiap bulan.
2. **Lapisan 2 — `laporan/<tahun>/<MM - Bulan>/_meta.yaml` (Monthly Ledger):** Catatan audit terstruktur per bulan (peta pekerjaan, register ID bukti, dan daftar bukti yang masih kurang).
3. **Lapisan 3 — File `.md` per RHK:** Sumber naskah tunggal yang ringan dibaca ulang kapan saja dan langsung dicompile menjadi `.pdf`.

---

## Struktur Folder

```text
.
├── AGENTS.md                        # Aturan utama lintas AI Agent
├── CLAUDE.md                        # Pointer otomatis untuk Claude Code
├── .agents/skills/skp-bukti-dukung/ # Skill utama + referensi aturan penulisan, PII, & QA visual
├── docs/                            # Panduan Setup & Penggunaan versi PDF siap unduh
├── config/                          # Profil instansi & daftar RHK (auto-dibuat saat onboarding)
├── inbox/                           # Folder drop screenshot opsional bagi pengguna
├── scripts/
│   ├── setup_env.py                 # Cek & pasang dependensi Python (.venv) otomatis
│   ├── init_month.py                # Buat struktur folder bulan baru
│   ├── render_pdf.py                # Compile .md -> .pdf + masking PII permanen (Pillow)
│   └── qa_render.py                 # Render halaman PDF -> PNG untuk QA visual
├── examples/                        # Contoh fiktif siap uji coba
└── laporan/                         # Arsip laporan aktual Anda per tahun/bulan (di-gitignore)
```

---

## Privasi & Keamanan Data

File `.gitignore` secara bawaan mengabaikan `laporan/`, `config/profile.yaml`, `config/rhk/*.yaml` (kecuali `*.example.yaml`), `inbox/`, dan `tmp/`. Dengan demikian, jika Anda melakukan *fork* atau kontribusi balik ke repositori publik, **data SKP dan screenshot asli Anda tidak akan ikut terunggah**.

---

## Uji Coba Cepat (Opsional untuk Developer)

```bash
python scripts/setup_env.py
.venv/Scripts/python scripts/render_pdf.py "examples/2026/01 - Januari/01 - Pengelolaan Layanan Digital.md" --profile config/profile.example.yaml
.venv/Scripts/python scripts/qa_render.py "examples/2026/01 - Januari/01 - Pengelolaan Layanan Digital.pdf"
```

*(Di macOS/Linux, ganti `.venv/Scripts/python` dengan `.venv/bin/python`.)*

---

## Lisensi

[MIT License](LICENSE)
