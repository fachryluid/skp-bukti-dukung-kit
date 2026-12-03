# Aturan Penyamaran Data Pribadi & Sensitif (PII Redaction)

Screenshot aplikasi, WhatsApp, atau dasbor pemerintahan sering memuat data pribadi atau informasi sensitif yang tidak seharusnya tampil di PDF bukti dukung.

## 1. Jenis Data yang Wajib Disamarkan
- **Nomor telepon / WhatsApp** pelapor, petugas, atau anggota grup.
- **Email pribadi**, NIK, NIP orang lain yang tidak relevan, atau kredensial/token/API key.
- **Daftar percakapan chat lain** di sidebar WhatsApp/Telegram yang tidak berkaitan dengan bukti.
- **Identitas numerik pesan / ID percakapan pada URL** apabila memuat nomor telepon atau identitas internal sensitif.
- **Data pribadi masyarakat** yang tampak di tabel/formulir aplikasi jika tidak diperlukan sebagai bukti.

## 2. Hal yang TIDAK Boleh Tertutup
- Isi pesan/keluhan relevan yang menjadi bukti kerja.
- Tanggal, jam, nomor tiket resmi, status proses (`Selesai`, `Closed`, `Berhasil`), dan angka indikator kinerja.

## 3. Cara Kerja Penyamaran (Non-Destruktif di Sumber, Permanen di PDF)
- **File gambar asli di `assets/` tidak pernah diubah.**
- Koordinat penyamaran dicatat pada atribut `masks` di blok `:::evidence` dalam file `.md`:
  ```yaml
  masks:
    - [x1, y1, x2, y2]
  ```
  Koordinat menggunakan skala normalisasi `0.0` sampai `1.0`, diukur dari **pojok kiri-atas `(0, 0)` ke pojok kanan-bawah `(1, 1)`**.
- Saat `scripts/render_pdf.py` dijalankan, **Pillow** menggambar blok penutup langsung pada salinan raster sementara sebelum ditanamkan ke PDF. Dengan begitu:
  - Gambar sumber tetap asli dan bisa dikoreksi kapan saja.
  - Data yang disamarkan di PDF **benar-benar hilang dari piksel gambar PDF** (tidak bisa di-copy atau diekstrak lagi dari stream PDF).
- Selalu catat secara singkat pada caption gambar jika ada penyamaran, misalnya: *"Nomor telepon dan daftar percakapan lain disamarkan pada salinan PDF."*
- Setelah render, **wajib periksa hasil masking melalui Visual QA** (`scripts/qa_render.py`) untuk memastikan koordinat tepat sasaran dan tidak meleset.
