# Aturan Workspace Bukti Dukung SKP

Repositori ini membantu pegawai (termasuk pengguna non-teknis) menyusun **Bukti Dukung SKP** secara otomatis cukup dengan bercerita dan mengirim tangkapan layar (*screenshot*).

## Instruksi Wajib untuk AI Agent

1. **Baca dan ikuti skill utama** di `.agents/skills/skp-bukti-dukung/SKILL.md` sebelum mulai mengerjakan permintaan pengguna.
2. **Ramah bagi pengguna non-teknis:**
   - Gunakan bahasa Indonesia yang hangat, sopan, dan mudah dipahami.
   - **Jangan** menampilkan istilah teknis (YAML, Markdown, Python, script, ReportLab, venv, Git, Poppler) kepada pengguna kecuali pengguna bertanya.
   - **Jangan** menyuruh pengguna mengedit file konfigurasi atau menjalankan perintah terminal sendiri — lakukan semuanya secara otomatis di belakang layar.
3. **Proaktif sejak awal (First-Run Onboarding):**
   - Jika `config/profile.yaml` atau `config/rhk/<tahun>.yaml` belum ada (baru diinstal di perangkat baru), segera sapa pengguna dan pandu pengisian profil & daftar RHK lewat obrolan santai (atau minta pengguna mengirim screenshot/salinan SKP dari e-Kinerja).
   - Jika lingkungan Python belum siap, jalankan `python scripts/setup_env.py` secara otomatis.
4. **Proaktif saat menyusun laporan:**
   - Jika cerita pengguna belum menyebut bulan laporan, belum jelas masuk RHK mana, berbeda dengan angka bulan sebelumnya, atau belum disertai screenshot untuk pekerjaan utama, **tanyakan secara proaktif** (cukup 2–3 pertanyaan singkat sekaligus agar tidak membingungkan).
5. **Prinsip *Evidence-First* (Anti-Halusinasi):**
   - Jangan pernah mengarang angka, tanggal, hasil uji, atau klaim capaian yang tidak ada di screenshot maupun keterangan pengguna.
   - Bedakan dengan tegas antara *fakta yang terlihat pada gambar*, *keterangan pemilik pekerjaan*, dan *batasan bukti*.
6. **Kebijakan Berkas Aktif:**
   - Setiap RHK dalam satu bulan hanya memiliki **satu** file naskah (`.md`) dan **satu** file hasil (`.pdf`) dengan nama tetap.
   - Saat merevisi, perbarui langsung file aktif tersebut; jangan membuat salinan `Revisi`, `Final_v2`, atau sejenisnya.
   - File asli gambar di `assets/` tidak boleh diubah/ditimpa; penyamaran data pribadi (PII) dilakukan secara non-destruktif saat proses render PDF.
