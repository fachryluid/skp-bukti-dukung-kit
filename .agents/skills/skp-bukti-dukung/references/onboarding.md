# Panduan Onboarding Pengguna Baru (Non-Teknis)

Gunakan panduan ini jika `config/profile.yaml` atau `config/rhk/<tahun>.yaml` belum ada (misalnya saat repositori baru dipasang di perangkat baru).

## Tujuan
Menyiapkan seluruh konfigurasi dan lingkungan kerja **tanpa meminta pengguna mengedit file kode atau menjalankan perintah terminal**.

## Langkah Wawancara Proaktif

### 1. Sapaan & Pengumpulan Profil (Maksimal 1 pesan ringan)
Sapa pengguna dengan ramah, lalu minta informasi dasar berikut secara santai:
- Nama Instansi / Pemda (contoh: *Pemerintah Kabupaten Contoh*).
- Nama Unit Kerja / OPD (contoh: *Dinas Komunikasi dan Informatika*).
- Tahun SKP yang sedang dikerjakan (contoh: *2026*).
- *(Opsional)* Nama pegawai dan jabatan jika ingin dicantumkan di metadata dokumen.

### 2. Pengumpulan Daftar RHK / Target SKP
Tawarkan dua cara paling mudah kepada pengguna:
- **Cara termudah:** *"Bapak/Ibu boleh langsung kirim screenshot tabel RHK dari aplikasi e-Kinerja, nanti saya bacakan dan rapikan otomatis."*
- **Atau ketik biasa:** *"Atau cukup sebutkan saja daftar tugas/RHK utama Bapak/Ibu beserta target tahunannya."*

Untuk setiap RHK, pastikan Anda mendapatkan (atau bantu rapikan menjadi):
- Nomor urut (`01`, `02`, `03`, dst.) dan kode singkat (`APP`, `VM`, `SUB`, dst.).
- Judul RHK resmi.
- Indikator & target (kuantitas, kualitas, waktu) bila ada.

### 3. Simpan Konfigurasi & Cek Lingkungan Otomatis
1. Buat `config/profile.yaml` berdasarkan `config/profile.example.yaml`.
2. Buat `config/rhk/<tahun>.yaml` berdasarkan `config/rhk/2026.example.yaml`.
3. Buat `laporan/<tahun>/_context.yaml` awal yang kosong/terstruktur.
4. Jalankan `python scripts/setup_env.py --check`. Jika paket belum terpasang, jalankan `python scripts/setup_env.py` dan beri tahu pengguna singkat (*"Sebentar ya, saya siapkan dulu alat pembuat PDF-nya..."*).

### 4. Konfirmasi & Mulai Bercerita
Setelah siap, tampilkan ringkasan singkat (daftar RHK yang sudah tercatat) dan ajak pengguna langsung mulai:
> *"Siap! Profil dan 3 RHK Bapak/Ibu sudah saya catat. Sekarang Bapak/Ibu tinggal cerita saja kegiatan bulan ini dan kirim screenshot buktinya di sini."*
