# VocabNesia V3.1 — Bulk Import System

## Penggunaan
1. Buka Kamus, Tambah Kata, atau Data → Bulk Import.
2. Unduh template CSV/Excel atau pilih file CSV, TSV, TXT, JSON, XLSX. Google Sheets: File → Download → CSV. Anki: File → Export → Notes in Plain Text, kolom front/back; format HTML line break dibaca sebagai teks. Bisa tempel daftar `kata — arti`.
3. Pilih header, sesuaikan kolom (word dan meaning_id wajib), lalu Validasi & preview. Periksa statistik serta laporan masalah. Import menambah kata, bukan mengganti data. Opsi hari ini mengatur tanggal baru.
4. Setelah impor, buka permainan → vocabulary hari ini atau koleksi pribadi. Riwayat menyimpan 30 batch; undo melindungi kata yang sudah diedit/dilatih/favorit. Ekspor cadangan JSON secara berkala.

## Format
`word,meaning_id,part_of_speech,category,definition_en,ipa,synonyms,antonyms,usage_en,example_en,example_id,spelling_variants,cefr,source`.
IPA, sinonim, antonim dan CEFR diimpor sebagai metadata sumber, bukan dihasilkan/dikonfirmasi otomatis. Ejaan alternatif dipisahkan koma/titik koma. Duplikat dinilai menurut bentuk kata ternormalisasi (belum mendukung multi-sense). CSV mendukung kutipan dan koma dalam kutipan. XLSX membaca worksheet pertama, nilai sel biasa/shared strings/cached; tidak mengeksekusi rumus. Tidak menerima `.xls`. Maks 20 MB dan 10.000 baris per batch; kapasitas simpan sebenarnya ditentukan kuota browser. Impor dibatalkan bila simpan gagal.

## Admin (bukan halaman admin terautentikasi)
Ekspor kandidat master JSON dari preview, telaah arti, sumber, izin publikasi dan metadata. Jalankan `python tools/admin_import.py master index.html candidates.json` untuk dry run; ulangi dengan `--apply` hanya setelah telaah. Script menambahkan ID stabil baru dan menaikkan revisi seed/cache. Pengguna lama menerima entri baru tanpa menghapus progres atau menghidupkan lagi entri seed lama yang dihapus. Cadangkan repository, lakukan pengujian, tinjau diff, commit/push secara manual. Script tidak memerlukan token atau akses jaringan. Snapshot release baru masuk `data/master-releases/`; SQLite/CSV arsip asal tetap di Drive, belum dibuat ulang otomatis. Untuk `.apkg` lama: `python tools/admin_import.py anki deck.apkg candidates.json`; hanya database SQLite collection.anki2/anki21 yang tidak terkompresi, dua field pertama dianggap front/back; format baru ekspor TXT. Google Sheets tidak disinkronisasi otomatis; impor CSV dari hasil ekspor.

## QA dan roadmap
Uji Chromium melalui `page.set_content` dan simulasi localStorage: CSV, duplikat, data invalid, pemetaan, TSV, JSON, teks Anki, template XLSX, undo aman, rollback kuota, metadata, kompatibilitas backup, mobile. Pengujian penyimpanan fisik, cross-browser dan PWA produksi diperlukan. Migrasi fondasi IndexedDB tersedia sejak V3.2; uji kapasitas 10.000–50.000 entri, backend/admin autentikasi, sinkronisasi Google Sheets, direct APKG baru, multi-sense, audit sumber dan lisensi adalah roadmap berikutnya.

## V3.2.1
Benchmark 10.000 baris sintetis dalam database sementara, dan tes upload CSV UI pada simulator berhasil. Kuota dan performa native tetap bergantung perangkat. Lihat `docs/STORAGE_MANAGER.md`.
