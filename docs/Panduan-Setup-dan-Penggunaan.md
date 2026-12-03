---
judul: Panduan Setup dan Penggunaan
short_title: Panduan Setup & Penggunaan
periode_label: SKP Bukti Dukung Kit
subtitle: "PANDUAN PRAKTIS UNTUK PENGGUNA NON-TEKNIS • EDISI OPEN-SOURCE"
---

**SKP Bukti Dukung Kit** membantu pegawai menyusun dokumen PDF **Bukti Dukung SKP bulanan** secara otomatis cukup dengan **bercerita kegiatan bulan ini** dan **mengirim tangkapan layar (screenshot)** kepada AI Agent. Anda tidak perlu memahami pemrograman, tidak perlu mengedit file konfigurasi, dan tidak perlu menyusun tata letak PDF secara manual.

## Apa yang Didapat Pengguna?

<!-- widths: 32, 68 -->
| Keunggulan | Manfaat bagi Pengguna |
|---|---|
| Cukup bercerita | Tulis kegiatan dengan bahasa sehari-hari; AI menyusunnya menjadi narasi formal pemerintahan. |
| Pengaturan awal otomatis | Cukup kirim screenshot tabel RHK dari e-Kinerja, AI otomatis mencatat profil dan daftar target Anda. |
| Ingat konteks bulan lalu | AI otomatis mengingat inventaris terakhir dan pekerjaan yang belum selesai dari bulan sebelumnya. |
| Jujur sesuai bukti | AI tidak mengarang angka/tanggal dan selalu menandai batas bukti secara transparan. |
| Aman untuk data pribadi | Nomor telepon, email pribadi, atau chat tak terkait otomatis disamarkan pada salinan PDF tanpa merusak screenshot asli. |

## Persiapan di Perangkat Baru (Sekali Saja)

Sebelum mulai, pastikan dua hal berikut sudah terpasang di komputer Anda:

1. **Python versi 3.10 atau lebih baru** — Unduh dari `python.org`. Saat instalasi di Windows, pastikan mencentang pilihan **Add Python to PATH**.
2. **Satu aplikasi AI Agent** — Pilih salah satu yang Anda gunakan, misalnya **Antigravity**, **Claude Code**, **Codex**, atau **Cursor**.

## Cara Mengunduh Kit Ini

1. Unduh langsung paket ZIP melalui tautan berikut: [Unduh SKP Bukti Dukung Kit (ZIP)](https://github.com/fachryluid/skp-bukti-dukung-kit/archive/refs/heads/main.zip) — atau kunjungi halaman repositori di [github.com/fachryluid/skp-bukti-dukung-kit](https://github.com/fachryluid/skp-bukti-dukung-kit).
2. Ekstrak file ZIP hasil unduhan ke folder yang mudah Anda ingat, misalnya di `Documents/Workspace SKP`.
3. *(Opsional untuk pengguna Git)* Anda juga dapat mengunduh melalui `git clone https://github.com/fachryluid/skp-bukti-dukung-kit.git`.

> Catatan: Anda tidak perlu menginstal paket tambahan secara manual. Saat pertama kali mengobrol, AI Agent akan menyiapkan alat pembuat PDF secara otomatis di belakang layar.

<!-- pagebreak -->

# Langkah 1: Pengaturan Awal (Onboarding)

Pengaturan awal hanya dilakukan **satu kali** saat pertama kali memakai folder ini di komputer baru.

## Cara Memulai

1. Buka aplikasi AI Agent pilihan Anda.
2. Pilih **Open Folder**, lalu arahkan ke folder hasil ekstrak (`Workspace SKP`).
3. Buka kolom chat dan ketik pesan sederhana, misalnya:

> "Halo, saya baru pertama kali pakai folder ini. Tolong bantu siapkan untuk membuat bukti dukung SKP saya."

## Apa yang Akan Ditanyakan AI?

AI akan memandu Anda lewat obrolan singkat (tidak perlu mengedit file apa pun):

1. **Identitas Instansi:** Nama Pemda/Instansi, nama Unit Kerja/OPD, dan tahun SKP yang sedang dikerjakan.
2. **Daftar RHK / Target SKP:** Cara paling praktis adalah **mengirim screenshot tabel RHK Anda langsung dari aplikasi e-Kinerja** ke kolom chat. AI akan membacanya dan menyimpan daftar RHK Anda secara otomatis.
3. **Penyiapan Alat PDF:** AI akan memeriksa dan menyiapkan komponen pembuat PDF secara otomatis di komputer Anda.

## Pembagian Tugas: Anda vs AI Agent

<!-- widths: 45, 55 -->
| Yang Anda Lakukan | Yang Dikerjakan AI di Belakang Layar |
|---|---|
| Menyebutkan nama instansi & unit kerja | Menyimpan profil kop dan tema PDF di folder `config/` |
| Mengirim screenshot daftar RHK e-Kinerja | Merapikan daftar RHK, kode, dan target tahunan |
| Bercerita kegiatan bulanan + kirim screenshot | Memetakan cerita ke tiap RHK, mengecek kesinambungan bulan lalu, dan menyamarkan data pribadi (PII) |
| Menjawab 2–3 pertanyaan klarifikasi singkat | Menghasilkan PDF siap cetak dan memeriksa kerapian tiap halaman secara visual |

<!-- pagebreak -->

# Langkah 2: Cara Pakai Rutin Setiap Bulan

Setelah pengaturan awal selesai, setiap akhir bulan Anda cukup mengikuti **4 langkah sederhana**:

1. **Buka chat dan ceritakan kegiatan bulan ini**  
   Contoh: *"Saya mau bikin bukti dukung bulan November. Bulan ini kami melakukan pemeliharaan rutin portal, pembaruan fitur pengaduan, dan koordinasi 3 tiket server."*
2. **Kirim tangkapan layar (screenshot) bukti kerja**  
   Anda bisa langsung menempelkan (*paste*) gambar di kolom chat, atau menaruh file gambar ke dalam folder `inbox/` lalu memberi tahu AI.
3. **Jawab pertanyaan singkat dari AI (jika ada)**  
   AI akan bersikap proaktif: jika ada bulan yang belum disebut, angka yang berbeda dari bulan lalu, pekerjaan bulan lalu yang sebelumnya belum selesai, atau bukti yang kurang, AI akan menanyakannya secara singkat agar laporan akurat.
4. **Ambil file PDF hasil jadi**  
   Semua dokumen tersimpan rapi di folder `laporan/<Tahun>/<Bulan>/`, misalnya `laporan/2026/11 - November/`. Setiap RHK menghasilkan **satu file PDF** dengan nama tetap yang siap diunggah ke e-Kinerja.

## Tips Praktis agar Laporan Makin Rapi

- **Jika kegiatan bulan ini hanya rutin seperti bulan lalu:** Cukup sampaikan *"bulan ini melanjutkan kegiatan rutin bulan sebelumnya"*. AI akan menyusun narasi kelanjutan rutin secara jujur tanpa menghitung ulang capaian bulan lalu, dan dapat memakai ulang bukti acuan bulan sebelumnya atas persetujuan Anda.
- **Jika ada screenshot susulan:** Tidak perlu mengulang dari awal. Cukup kirim gambar tambahannya di chat dan katakan *"tolong tambahkan ke laporan bulan ini"*. AI akan langsung memperbarui file PDF yang sama tanpa membuat salinan ganda (`Revisi_v2`, `Final_Final`, dst.).
- **Jika ada nomor HP atau chat pribadi di screenshot:** Anda tidak perlu menyensor gambar secara manual. AI akan mendeteksi dan menutup data sensitif secara permanen pada salinan PDF, sementara file gambar asli Anda tetap utuh di folder `assets/`.

<!-- pagebreak -->

# Privasi Data & Pemecahan Masalah

## Keamanan Data Pribadi dan Instansi

Repositori ini dirancang aman untuk dipakai secara pribadi sekaligus aman jika dibagikan ulang (*open-source*). Secara bawaan, seluruh folder yang berisi data asli Anda **tidak akan ikut terunggah ke GitHub**:

<!-- widths: 34, 66 -->
| Lokasi di Komputer Anda | Isi & Status Privasi |
|---|---|
| `config/profile.yaml` | Nama instansi, unit kerja, dan profil lokal (diabaikan Git). |
| `config/rhk/<tahun>.yaml` | Daftar RHK dan target tahunan Anda (diabaikan Git). |
| `laporan/<tahun>/` | Seluruh naskah, PDF bukti dukung, screenshot asli, dan catatan riwayat bulanan (diabaikan Git). |
| `inbox/` dan `tmp/` | Folder drop screenshot sementara dan hasil pemeriksaan visual (diabaikan Git). |

## Tanya Jawab & Pemecahan Masalah Singkat

<!-- widths: 36, 64 -->
| Kendala / Pertanyaan | Solusi Cepat |
|---|---|
| **Di mana file PDF hasil jadinya?** | Buka folder `laporan/<Tahun>/<Bulan>/` di dalam workspace Anda. |
| **Apakah saya harus selalu ingat laporan bulan lalu?** | Tidak perlu. AI otomatis menyimpan ringkasan kondisi terakhir di tiap tahun sehingga bulan berikutnya langsung nyambung. |
| **Bagaimana jika ingin merevisi kalimat atau angka?** | Cukup ketik permintaan revisi di chat (misal: *"ubah jumlah server jadi 12 dan tambahkan keterangan tiket ini"*). AI akan memperbarui file aktif yang sama. |
| **Muncul pesan Python tidak ditemukan?** | Pasang Python 3.10+ dari `python.org` (centang *Add Python to PATH*), tutup lalu buka kembali aplikasi AI Agent, dan minta AI mencoba lagi. |
| **Ingin melihat contoh hasil terlebih dahulu?** | Buka folder `examples/2026/01 - Januari/` untuk melihat contoh naskah dan PDF fiktif lengkap dengan contoh penyamaran nomor telepon. |

> Panduan ini disusun dan dicetak menggunakan mesin pembuat PDF bawaan SKP Bukti Dukung Kit.
