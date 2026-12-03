# Checklist Pemeriksaan Visual PDF (Visual QA)

Setiap kali PDF selesai dibuat atau direvisi dengan `scripts/render_pdf.py`, **wajib** lakukan pemeriksaan visual sebelum menyerahkan hasilnya ke pengguna.

## Langkah Pemeriksaan
1. Jalankan:
   ```bash
   python scripts/qa_render.py "laporan/<tahun>/<MM - NamaBulan>/<nama-file>.pdf"
   ```
   Script akan merender setiap halaman PDF menjadi file PNG di `tmp/qa/<slug-pdf>/page-01.png`, dst., sekaligus mencetak ringkasan jumlah halaman dan panjang teks tiap halaman.
2. **Buka setiap file PNG hasil render** dan periksa poin-poin berikut:
   - [ ] **Header & Footer:** Nama instansi, unit kerja, periode, judul singkat, dan nomor halaman (`1 / N`) tampil bersih dan tidak bertabrakan dengan isi.
   - [ ] **Tipografi & Margin:** Tidak ada teks terpotong di tepi kanan/bawah, tidak ada teks bertumpuk.
   - [ ] **Keseimbangan Halaman:** Tidak ada halaman yang hanya berisi 1–2 baris sisa (*widow/orphan*) atau ruang kosong terlalu jomplang.
   - [ ] **Gambar & Caption:** Gambar tidak gepeng/terdistorsi, terbaca jelas, dan caption berada tepat di bawah gambar pada halaman yang sama.
   - [ ] **Penyamaran PII:** Kotak penutup tepat menutupi nomor HP/data sensitif dan tidak menutupi informasi bukti yang penting.
   - [ ] **Konsistensi Fakta:** Angka, ID bukti (`A-01`, `VM-01`, dst.), dan tanggal cocok antara ringkasan halaman 1 dan halaman rincian.
3. Jika ditemukan cacat tata letak:
   - Perbaiki di file `.md` (misal sesuaikan `max_height`, tambah/geser `<!-- pagebreak -->`, atau ringkas 1 kalimat).
   - Render ulang PDF dan QA ulang sampai seluruh halaman bersih.
