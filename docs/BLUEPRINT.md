# VocabNesia — Learn. Play. Remember.
## Blueprint pengembangan | V3.0 beta | 28 November 2026

### 1. Visi dan posisi produk
Kamus pembelajaran Inggris–Indonesia yang mengubah kata temuan sehari-hari menjadi sesi retrieval practice. Target: pelajar, mahasiswa, profesional dan pengguna umum Indonesia; bahasa Inggris sehari-hari, akademik dan bisnis. Platform independen. Ukur keberhasilan dari kebiasaan belajar, retensi kata 7/30 hari dan kualitas data, bukan klaim kenaikan band.

### 2. Alur pengguna dan lingkup beta
Beranda → cari kata dalam Kamus → tambah/edit kata (arti wajib, definisi, contoh, kolokasi, variasi ejaan opsional) → pilih koleksi harian/pribadi/favorit/jatuh tempo/sulit/semua → latihan → umpan balik → pengulangan. Progres mencatat kata unik harian, akurasi, XP, level, streak dan achievement. Target default 10 kata, dapat diubah 1–200. Mode terang/gelap; responsif. Tidak perlu akun. Cadangan JSON dan ekspor CSV. Audio browser bila didukung.

### 3. Database dan tata kelola
CSV dan Anki identik 2.840 entri. 400 entri starter, 176 overlap, hasil 3.064 kata unik. ID starter dipertahankan untuk kata yang overlap; ID VN-xxxx untuk entri baru. Arti/kelas kata berbeda pada starter disimpan dalam legacy_meaning_id/legacy_pos; arti CSV diutamakan pada database baru. Kategori lama dipertahankan bila ada; lainnya dikelompokkan menurut buku sumber atau sumber belum terverifikasi. 200 entri CSV eksplisit Source unverified; semua rujukan buku masih perlu dicek. 224 entri hanya starter belum mempunyai definisi dan contoh lengkap. Tidak mengarang IPA, CEFR, band, sinonim, atau contoh terjemahan. Semua hak penggunaan data dan rujukan perlu ditinjau sebelum rilis komersial. Lihat data-audit.json untuk angka teknis.

Database master: SQLite (vocabulary), JSON, CSV; aplikasi web memakai seed JSON tertanam dan IndexedDB per origin pada V3.2, bukan akses langsung SQLite. Kunci id stabil, word unik; definisi, contoh, kategori, sumber, status verifikasi, alternatif ejaan. User state: words, reviews (attempts, correct, streak, due, last), activity (tanggal, attempts, correct, ids), goal. Ekspor backup menyimpan state. V2 legacy key dibaca bila V3 belum ada; backup lama digabung dengan seed V3 tanpa menimpa data pribadi. Uji migrasi riil sebelum upgrade; ekspor V2 terlebih dahulu. Data dapat hilang bila browser dibersihkan; tidak tersinkron antar perangkat. Jangan mengunggah backup pribadi ke repo publik.

### 4. Gamifikasi dan pedagogi
Enam permainan: flashcard (penilaian sendiri), tebak arti, tebak kata, ketik kata, cocokkan, susun huruf. Kata baru otomatis masuk koleksi hari ini. XP 10 benar dan 2 salah; level = 1 + floor(XP/250). Streak menghitung hari latihan beruntun termasuk kemarin bila hari ini belum latihan. Achievement First Step, 100 XP, 3-day streak, Word Collector (20 kata pribadi), Master 20 (20 kata dengan 3 benar beruntun). Salah jatuh tempo hari ini; benar 1, 3, 7, 14, 30 hari. Tidak ada penalti kehilangan XP, leaderboard, atau skor band palsu. XP adalah indikator aktivitas, bukan penguasaan bahasa; flashcard self-report. Gamifikasi lokal tidak anti-cheat. Achievement dihitung dari kondisi terkini, bukan permanen.

### 5. Arsitektur dan distribusi
Static HTML/CSS/JS tanpa build dependency, manifest web app, service worker cache shell, aset SVG dan ikon PNG 192/512. HTTPS/localhost diperlukan untuk service worker; file HTML bisa dibuka lokal pada browser yang mengizinkan, tetapi instalasi PWA dan offline cache memerlukan hosting. SQLite untuk pengelolaan master/editor, JSON seed untuk runtime. Repository yang disarankan VocabNesia/vocabnesia.github.io, branch main, Pages root. Jangan mengganti repositori lama tanpa backup. Upload folder proyek (bukan ZIP) ke repository, Settings → Pages → Deploy from a branch → main /(root). Verifikasi HTTPS, cache offline dan manifest, smoke test mobile. URL target https://vocabnesia.github.io/ hanya setelah publikasi berhasil. Folder proyek: https://drive.google.com/drive/folders/1KCtbwCq0AVkV_O6O6VyCdl7FFtZo9AsP.

### 6. Roadmap dan acceptance gates
- V3.0 beta: integrasi 3.064 entri, brand, enam mode, progres lokal. Gate: unik, SQLite integrity ok, JS syntax, smoke test seluruh mode, aksesibilitas, backup/reload, PWA offline, migrasi V2 dan audit lisensi.
- V3.1 (2–4 minggu, estimasi): telaah sumber 200+ entri, kamus multi-sense, kategori topik, contoh terjemahan yang direview, batch import CSV dengan preview dan dedupe. Gate: 100% perubahan tercatat dan reviewer menyetujui.
- V3.2 (4–8 minggu): IndexedDB dengan migrasi versioned, algoritme SRS yang tervalidasi, tes recall tertunda, histori permanen achievement, audio UK/US, filter level hanya dari sumber sah. Gate: tidak kehilangan data pada upgrade, tes offline dan perangkat nyata.
- V4 (2–4 bulan): akun opsional, PostgreSQL/Supabase dengan RLS, sinkronisasi konflik, admin editor, kebijakan privasi, consent analytics minimal, penghapusan akun dan ekspor data. Gate: security review dan recovery test; tidak ada data pribadi di Pages.
- V5: deck TOEFL/TOEIC/Business English, pengayaan menuju 5.000–10.000 entri terverifikasi, app store bila produk tervalidasi. Gate: retention dan feedback pengguna, kelayakan merek, hak materi dan biaya operasional.

### 7. KPI dan release checklist
Metrik usulan: persentase sesi selesai, pengguna aktif harian/mingguan, retensi D7/D30, recall benar setelah 7/30 hari, jumlah entri dengan sumber diperiksa, bug kehilangan data (target nol). Baseline belum tersedia. P0: data loss, kesalahan makna, gagal membuka aplikasi; P1: mode latihan dan aksesibilitas; P2: polish. Test sebelum publikasi: pencarian dua bahasa, tambah/edit/hapus/favorit, duplikat, permainan satu kata dan match minimal dua, nilai salah/benar dan due, rollover tanggal lokal, impor backup invalid, quota storage, dark mode, ukuran 390/768/1440, offline setelah load pertama. Publikasi setelah akses organisasi dan pengujian runtime terkonfirmasi.

## V3.1 — Bulk Import System
Platform pembelajaran bahasa Inggris umum. Fitur lokal: CSV/TSV/TXT/JSON/XLSX, paste, mapping, preview, duplikat, validasi, ekspor kandidat master, history/undo aman, template, IPA/sinonim/antonim/CEFR. Detail implementasi dan batasan: `docs/BULK_IMPORT.md`. Admin: dry-run dan apply kandidat master melalui script lokal; revisi seed memperbarui pengguna lama tanpa mereset progres. Integrasi Google Sheets langsung, APKG modern langsung, admin cloud dan validasi editorial lanjutan belum tersedia.

## V3.2 — IndexedDB foundation
Implementasi: empat object store (`words`, `reviews`, `activity`, `meta`), transaksi atomik, revisi antar-tab, migrasi legacy tanpa menghapus backup, rollback, status UI, dan kompatibilitas bulk import. Lihat `docs/INDEXEDDB.md`. Pengujian simulasi selesai; pengujian penyimpanan asli dan kapasitas 50.000 entri masih merupakan release gate. V3.2 lanjutan: query index/cursor, paginasi, worker, kuota/persistensi, SRS adaptif, audit editorial.

## V3.2.1 — Database Storage Manager
Implementasi dashboard kuota/usage origin, persistent storage opsional, statistik record dan koleksi, audit baca-saja, ekspor JSON, benchmark 10.000 dalam database sementara terisolasi. Hasil simulasi: 13.064 entri terverifikasi, cleanup lulus, upload CSV UI lulus, seed identik. Lihat `docs/STORAGE_MANAGER.md` dan `docs/STORAGE_BENCHMARK.json`. Gate selanjutnya: native IndexedDB benchmark pada browser produksi, kemudian V3.3 pencarian berindeks, cursor/pagination dan optimasi startup untuk 25.000+ entri.
