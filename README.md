# VocabNesia V3.2.1 — Learn. Play. Remember.
Kamus dan platform pembelajaran kosakata Inggris–Indonesia independen. 3.064 entri bawaan, enam permainan, XP, level, streak, dan bulk import lokal. Buka https://vocabnesia.github.io/. Untuk pengujian lokal gunakan `python -m http.server 8000` dari folder proyek. Untuk PWA diperlukan HTTPS atau localhost.

Bulk Import: Kamus / Tambah Kata / Data → Bulk Import. CSV, TSV, TXT, JSON, Excel, paste, preview dan undo. Cadangan JSON penuh berbeda dari bulk import (restore mengganti seluruh data). File diolah di browser. Data pengguna kini disimpan dalam IndexedDB. Migrasi otomatis dari localStorage lama tanpa menghapus salinan lama. Batas kuota perangkat tetap berlaku. Template Excel di `assets/vocabulary-template.xlsx`.

Dokumentasi: `docs/BULK_IMPORT.md`, `docs/BLUEPRINT.md`, `docs/BRAND_GUIDELINES.md`, `docs/QA.md`. Alat admin offline `tools/admin_import.py` (tidak auto-push). Master SQLite/CSV dan rujukan asli disimpan pada paket Drive; seed aplikasi memiliki label koleksi umum. Hak publikasi sumber dan ketepatan linguistik perlu validasi. Tidak ada API key atau backend.

Panduan migrasi dan skema: `docs/INDEXEDDB.md`. Sebelum upgrade ekspor JSON dari versi lama; setelah upgrade cek Data → Penyimpanan database. Uji native IndexedDB dan PWA di origin target masih diperlukan.

Storage Manager: Data → Penyimpanan database; estimasi kapasitas origin, izin persistensi, statistik, audit baca-saja, benchmark 10.000 pada database sementara dan ekspor laporan JSON. Lihat `docs/STORAGE_MANAGER.md` dan `docs/STORAGE_BENCHMARK.json`. Uji native masih diperlukan.
