# Spesifikasi Format Dokumen Sumber (`.md`)

Setiap laporan RHK bulanan ditulis dalam **satu file Markdown** dengan frontmatter YAML di bagian atas, lalu dicompile menjadi PDF melalui `scripts/render_pdf.py`.

## 1. Penamaan File
- Folder bulan: `laporan/<YYYY>/<MM - NamaBulan>/` (contoh: `laporan/2026/10 - Oktober/`).
- File RHK: `<NN> - <Judul RHK>.md` dan hasil PDF `<NN> - <Judul RHK>.pdf`.
- Folder aset: `laporan/<YYYY>/<MM - NamaBulan>/assets/<slug-rhk>/`.

## 2. Frontmatter YAML (Wajib)

```yaml
---
rhk_id: LAYANAN
judul: Pengelolaan Layanan Digital Instansi
short_title: Pengelolaan layanan digital
periode: "2026-01"
periode_label: Januari 2026
subtitle: "BUKTI DUKUNG SKP • JANUARI 2026"
---
```

## 3. Elemen Markdown yang Didukung `render_pdf.py`

1. **Judul halaman baru (`# Judul`):**
   - Menjadi judul besar (21pt, warna aksen instansi).
   - Gunakan `<!-- pagebreak -->` pada baris tersendiri untuk memulai halaman baru secara eksplisit.
2. **Subjudul (`## Subjudul` atau `### Subjudul`):**
   - Menjadi heading seksi (12.5pt bold).
3. **Paragraf biasa:**
   - Mendukung penebalan `**teks**`, miring `*teks*`, dan kode inline `` `teks` ``.
4. **Catatan/Caption blok (`> teks catatan`):**
   - Blockquote dirender sebagai catatan kecil berwarna abu-abu (`caption` style, 9pt), cocok untuk catatan batas dokumentasi di bagian bawah halaman.
5. **Daftar bernomor / poin (`1. ...` atau `- ...`):**
   - Dirender rapi dengan indentasi.
6. **Tabel Markdown standar:**
   - Baris header otomatis diberi latar tipis dan garis bawah warna aksen.
   - Opsional: atur proporsi lebar kolom dengan komentar tepat di atas tabel, misal `<!-- widths: 30, 70 -->` (dalam persen).
7. **Blok Bukti Gambar (`:::evidence ... :::`):**
   ```markdown
   :::evidence
   id: L-01
   src: assets/layanan-digital/01-contoh-helpdesk.png
   caption: "**Bukti L-01.** Tampilan detail tiket HLP-2026-001 pada Sistem Helpdesk Layanan. Nomor telepon pelapor disamarkan pada salinan PDF. Tanggal pengambilan gambar tidak tercantum."
   max_height: 360
   masks:
     - [0.175, 0.56, 0.62, 0.64]
   :::
   ```
   - `src`: path relatif dari file `.md` (bisa menunjuk ke `assets/...` atau `../09 - September/assets/...` untuk bukti yang di-reuse).
   - `caption`: teks keterangan di bawah gambar (mendukung `**bold**`).
   - `max_height` *(opsional)*: batas tinggi gambar dalam poin PDF (default `380`) agar gambar dan caption tetap muat dalam 1 halaman tanpa terpotong.
   - `masks` *(opsional)*: daftar kotak penyamaran PII dalam koordinat normalisasi `[x1, y1, x2, y2]` (nilai `0.0`–`1.0` dari kiri-atas ke kanan-bawah).

## 4. Konvensi Tata Letak per Halaman
- **Halaman 1 (Ringkasan):** Judul RHK, subtitle periode, paragraf pengantar singkat, tabel ringkasan hasil/indikator, kesinambungan pekerjaan dari bulan lalu, dan catatan batas dokumentasi.
- **Halaman 2+ (Rincian & Bukti):** Idealnya 1–2 bukti per halaman, dipisahkan dengan `<!-- pagebreak -->` agar setiap halaman seimbang dan tidak ada teks yang tersisa 1–2 baris di halaman berikutnya.
