# Quality assurance — V3.0 beta
- Data: CSV vs Anki exact match all fields, 2,840 rows each; 3,064 unique combined; no blank required source fields; SQLite integrity_check ok.
- JavaScript: node --check passed.
- Browser: Chromium rendered desktop (1440px) and mobile (390px); no horizontal overflow at 390px. Smoke test passed: search enhance, display definition, add unique personal word, use it in flashcard, XP +10, streak 1, serialization of saved state, MC/reverse/typing/scramble/match each exercised with correct answer. No JS runtime errors observed in smoke test.
- Limitation: browser policy blocks file and localhost navigation in test environment. Tests used HTML rendered via set_content with an in-memory localStorage substitute, not actual persistent browser storage. No claim of verified reload, real device, accessibility conformance, TTS, service worker offline/install, production Pages or all edge cases. Test these on target origin. Screenshots are actual rendered HTML in test harness; data for test word not included in distribution.
- Editorial: no independent linguistic or source authenticity review; 200 entries explicitly unverified, other references supplied by user; 224 starter-only words have no full definitions/examples. Audit content rights and brand trademark before public/commercial release.


## V3.1
Uji Chromium menggunakan simulasi localStorage: impor CSV dengan kutipan, duplikasi dan invalid, TSV, JSON, Anki TXT, template XLSX, preview, undo melindungi XP/kata dilatih, rollback kuota, metadata, backup valid, layout mobile; enam game lama lulus uji dasar. Alat admin diuji memakai APKG SQLite sintetis dan master apply pada salinan temporer. Penyimpanan fisik/PWA/cross-browser belum diuji.

## V3.2
Node syntax check; Chromium dengan simulator transaksi IndexedDB (bukan API asli): inisialisasi baru, migrasi legacy dengan kata pribadi, favorit, XP dan histori, bulk import, undo aman, kegagalan kuota atomik dan retry, pemulihan snapshot dalam halaman baru, konflik revisi, status penyimpanan. Tidak ada penulisan data uji ke produksi. Browser environment menolak navigasi file://, localhost, dan origin uji; API IndexedDB pada about:blank ditolak. Pengujian asli di target origin, lintas browser, offline, dan benchmark 50.000 entri masih diperlukan.
Uji regresi tambahan: pencarian, tambah kata, enam permainan dengan jawaban benar dan transaksi asinkron berhasil pada simulator. Seed aplikasi identik dengan V3.1 (3.064 entri).

## V3.2.1
Storage Manager: audit sehat dan korupsi sintetis (duplikasi/review yatim), estimasi kuota simulasi, benchmark 10.000 (13.064 total, readback identik, database uji dihapus), impor CSV via UI 10.000, zero pageerror, regresi migrasi/rollback/konflik dan enam game lulus. Hasil pengukuran dalam `STORAGE_BENCHMARK.json`; bukan performa native. Seed identik; tidak ada data sintetis dalam distribusi.

## V3.3
Lulus simulasi Chromium: prefix/substring, ukuran halaman dan navigasi awal/akhir/jump, filter kategori/favorit, edit/hapus refresh indeks, upgrade schema 1→2, state identik, benchmark terisolasi 25.000 total melalui tiga batch CSV sintetis (readback/cleanup/indeks terverifikasi), regresi migrasi/undo/rollback/revisi serta 6 game. Node syntax check lulus. Navigasi ke origin uji tetap diblokir, sehingga hasil bukan native; `docs/SEARCH_BENCHMARK.json` menyimpan angka simulasi. Tidak mengubah seed 3.064 entri.
