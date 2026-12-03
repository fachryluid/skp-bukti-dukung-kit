# Aturan Penulisan Bukti Dukung SKP (*Evidence-First*)

Aturan ini memastikan setiap dokumen Bukti Dukung SKP siap diaudit oleh atasan penilai maupun inspektorat, jujur terhadap fakta, dan bebas dari halusinasi AI.

## 1. Prinsip Anti-Halusinasi & Kejujuran Bukti
- **Hanya tulis fakta yang terverifikasi:** Setiap angka, tanggal, nama sistem, nomor tiket, atau status harus berasal dari **screenshot yang dibuka langsung** atau **keterangan eksplisit pengguna**.
- **Bedakan 3 hal dengan jelas:**
  1. **Fakta dari gambar:** Apa yang benar-benar tertulis/tampil pada screenshot.
  2. **Keterangan pemilik pekerjaan:** Penjelasan pengguna yang tidak tampak di gambar (tulis secara lugas, misal: *"sesuai keterangan pemilik pekerjaan"* atau *"berdasarkan penjelasan pelaksana"*).
  3. **Batas bukti:** Hal yang *tidak* dibuktikan oleh gambar tersebut.
- **Jangan melebih-lebihkan capaian:**
  - Nama menu/fitur bukan ukuran capaian (contoh: menu berjudul *"Integrasi 100%"* tidak berarti capaian 100% jika angka di dasbor 1,6%).
  - Nilai keyakinan/skor pada satu sampel (misal 95% klasifikasi 1 pesan) bukan akurasi keseluruhan sistem.
  - Status tiket `Closed` tidak otomatis membuktikan seluruh implementasi teknis sudah selesai jika rinciannya tidak terlihat.
  - Posisi kumulatif pada dasbor tidak boleh diklaim sebagai seluruhnya hasil tambahan bulan berjalan.
- **Jangan mengubah zona waktu atau mengarang tanggal:**
  - Jika tanggal pengambilan screenshot tidak tampak di layar, tulis eksplisit: *"Tanggal pengambilan gambar tidak tercantum."*
  - Jangan menyimpulkan tanggal pekerjaan hanya dari metadata file (`mtime`).
  - Jika screenshot diambil di bulan berikutnya (misal 7 November untuk laporan Oktober), cantumkan secara jujur sebagai dokumentasi pasca-periode.

## 2. Kesinambungan & Larangan Hitung Ulang
- **Sambungkan dengan bulan sebelumnya:** Cek `_context.yaml` agar pekerjaan lanjutan disebut sebagai kelanjutan (bukan proyek baru dari nol).
- **Jangan menghitung ulang capaian bulan lalu:** Contoh: rasionalisasi 113 → 110 subdomain pada September tidak boleh dicatat ulang sebagai capaian baru pada Oktober; cukup sebut lingkup pengelolaan rutin 110 subdomain.
- **Koreksi inventaris:** Jika pengguna mengoreksi angka dari bulan lalu atau draf sebelumnya, catat angka terkoreksi secara konsisten dan jelaskan dasarnya secara singkat.

## 3. Pembagian Peran & Kewenangan
- Jika suatu pekerjaan melibatkan instansi/unit lain (misal PIC OPD lain atau Helpdesk pusat), pisahkan secara jelas mana bagian yang dikerjakan unit pengguna dan mana yang dikerjakan pihak lain.
- Jangan mengklaim pekerjaan pihak lain sebagai hasil kerja pengguna.

## 4. Aturan *Reuse* Bukti Bulan Sebelumnya
- Untuk pekerjaan rutin yang lingkupnya tidak berubah, bukti bulan sebelumnya **boleh dipakai ulang hanya atas persetujuan pengguna**.
- Wajib diberi penanda eksplisit pada caption (contoh: `Bukti SD-01 - dokumentasi September 2026.`).
- Jelaskan bahwa gambar dipakai sebagai acuan inventaris/sarana pengelolaan yang berlanjut, **bukan** sebagai bukti snapshot yang diambil pada bulan berjalan.
- Referensikan path relatif ke file asli bulan lalu; jangan menyalin/menduplikasi file gambarnya.

## 5. Gaya Bahasa & Struktur
- Gunakan Bahasa Indonesia formal pemerintahan (baku, lugas, objektif, tidak bertele-tele, tanpa bahasa promosi/marketing).
- Gunakan kalimat aktif atau pasif formal yang konsisten (*"Dilakukan pengelolaan..."* / *"Pengelolaan dilanjutkan..."*).
- Hindari kata *"klaim"* yang terkesan defensif di dalam badan PDF final; gunakan frasa netral seperti *"berdasarkan keterangan pemilik pekerjaan"*, *"tampilan menunjukkan..."*, atau *"belum terlihat pada dokumentasi yang disertakan"*.
- Hindari *orphan heading* dan usahakan 1 halaman memuat 1 topik/bukti secara utuh agar enak dibaca saat dicetak atau dibuka di layar.
