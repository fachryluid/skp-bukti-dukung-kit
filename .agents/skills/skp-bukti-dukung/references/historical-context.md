# Mekanisme Konteks Historis (3 Lapisan)

Agar agent tetap memahami kesinambungan pekerjaan dari Januari hingga Desember tanpa harus membaca seluruh laporan lama setiap bulan, gunakan sistem **3 Lapisan Konteks**.

---

## Lapisan 1: Rolling Annual State (`laporan/<tahun>/_context.yaml`)
**Wajib dibaca setiap kali memulai sesi** dan **wajib diperbarui setiap selesai menyusun/merevisi laporan**.

Struktur standar:
```yaml
tahun: 2026
last_completed_month: "2026-02"

baseline_inventaris:
  LAYANAN:
    jumlah_layanan: 4
    daftar_layanan:
      - Portal Informasi Instansi
      - Sistem Helpdesk Layanan
      - Aplikasi Persuratan Internal
      - Dasbor Monitoring Layanan
    catatan_penting: []
  INFRA:
    server_utama: 6
    server_pendukung: 4
    total: 10
    catatan_penting:
      - "Layanan notifikasi dijalankan sebagai container pada server portal; belum dihitung sebagai server baru."

proyek_berjalan:
  - id: HELPDESK_V2
    rhk: LAYANAN
    status: aktif_bertahap   # opsi: perencanaan | berjalan | aktif_bertahap | belum_selesai | selesai
    riwayat:
      "2026-01": "Peluncuran form pengaduan baru dan pengujian notifikasi otomatis."
      "2026-02": "Integrasi pelaporan tiket lintas unit kerja (15 dari 30 unit aktif)."
  - id: MONITORING
    rhk: LAYANAN
    status: belum_selesai
    riwayat:
      "2026-01": "Tahap konfigurasi awal."
      "2026-02": "Konfigurasi panel metrik masih dilanjutkan."

reusable_evidence:
  INFRA:
    sumber_bulan: "2026-01"
    files:
      - id: I-01
        path: "../01 - Januari/assets/infrastruktur-server/01-daftar-server.png"
        cakupan: "Inventaris 10 server aktif"
```

### Aturan Proaktif Berbasis `_context.yaml`
Saat pengguna mulai bercerita untuk bulan baru (misal Maret):
1. Cek semua item di `proyek_berjalan` dengan status `belum_selesai` atau `aktif_bertahap` — tanyakan secara singkat apakah ada progres bulan ini.
2. Bandingkan angka baru yang disebut pengguna dengan `baseline_inventaris` — jika berubah, tanyakan penyebab perubahannya agar delta tercatat jelas.
3. Jika ada RHK yang tidak disinggung pengguna, tanyakan apakah bulan ini bersifat kelanjutan rutin.

---

## Lapisan 2: Monthly Ledger (`laporan/<tahun>/<MM - NamaBulan>/_meta.yaml`)
Dibaca untuk bulan sebelumnya (`N-1`) dan ditulis/diperbarui untuk bulan berjalan (`N`). Menggantikan catatan teks bebas yang panjang.

Struktur standar:
```yaml
periode: "2026-02"
periode_label: Februari 2026
status: draf   # opsi: draf | final
terakhir_diperbarui: "2026-03-02"

pekerjaan:
  - id: LAYANAN-01
    rhk: LAYANAN
    kategori: utama   # utama | rutin
    ringkasan: "Integrasi pelaporan tiket lintas unit kerja"
    status_dukungan: lengkap   # lengkap | sebagian | keterangan_saja
    bukti: [L-01, L-02]
    batas: "Tanggal pengambilan gambar tidak tercantum; progres 15/30 unit merupakan posisi kumulatif."

register_bukti:
  - id: L-01
    rhk: LAYANAN
    file: "assets/layanan-digital/01-contoh-helpdesk.png"
    tanggal_tampil: "2026-02-19"
    tanggal_ambil: null
    fakta_didukung: "Tampilan tiket HLP-2026-014 berstatus Selesai."
    batas: "Tidak membuktikan waktu penyelesaian seluruh tiket bulan berjalan."
    pii_masked: true

kelengkapan_kurang:
  - "Rekap kegiatan pemeliharaan rutin Februari."
```

---

## Lapisan 3: Naskah Markdown Bulan Sebelumnya (`.md`)
Hanya dibaca *on-demand* (atau dicari dengan `grep`) apabila agent perlu:
- Menyamakan terminologi/gaya bahasa dengan bulan lalu.
- Mengecek detail narasi spesifik yang tidak dirangkum di `_context.yaml` atau `_meta.yaml`.
