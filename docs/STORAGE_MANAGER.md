# VocabNesia V3.2.1 — Database Storage Manager

Buka Data → Penyimpanan database · Storage Manager. Ekspor cadangan JSON terlebih dahulu; jangan menghapus site data.

## Kapasitas dan statistik
- Periksa kapasitas membaca `navigator.storage.estimate()` untuk pemakaian dan kuota origin (termasuk cache, bukan ukuran khusus IndexedDB). Browser dapat tidak menyediakan estimasi; UI menampilkan tidak tersedia. Sisa dan persentase bersifat perkiraan, bukan jaminan kapasitas.
- Minta penyimpanan persisten memanggil `navigator.storage.persist()` atas tindakan pengguna. Browser menentukan apakah diberikan. Tidak melindungi dari penghapusan manual, kehilangan perangkat, atau menggantikan backup.
- Statistik: total kata, koleksi pribadi, favorit, dikuasai, record review, hari aktif, batch impor, revisi, schema, dan ukuran UTF-8 JSON serialisasi (bukan ukuran fisik database).

## Audit integritas
Periksa integritas membaca empat object store tanpa mutasi. Validasi metadata dan urutan ID, kecocokan key record, bentuk backup, ID/kata ternormalisasi duplikat, kata/arti kosong, referensi review, CEFR dan format histori impor. Referensi aktivitas historis yang hilang setelah penghapusan kata hanya catatan, bukan korupsi. Maksimal 30 temuan per jenis; jika pembacaan database gagal, UI menampilkan pesan kegagalan. Audit tidak memperbaiki data, tidak menguji makna atau hak publikasi. Revisi kedaluwarsa meminta reload. Ekspor laporan JSON dapat berisi kata/ID lokal, simpan privat.

## Benchmark 10.000
Klik Jalankan benchmark 10.000 dan konfirmasi. Aplikasi membuat database IndexedDB sementara dengan nama unik dan schema yang sama, mengisi seed, membuat CSV sintetis, memanggil parser dan validator bulk import, menyimpan 10.000 kata dalam satu transaksi, membaca ulang dan membandingkan semua data, menjalankan audit, menutup dan menghapus hanya database uji. Tidak mengubah koleksi pengguna. Ukuran dan waktu bergantung perangkat, kuota, panjang entri dan beban browser. Jangan tutup tab selama uji. Jika proses terputus, database uji dapat tertinggal; jangan hapus database utama `VocabNesia`. Laporan JSON tersedia setelah berhasil. Benchmark tidak mengunggah data ke server.

## Pengujian rilis
`python tests/storage_manager_smoke.py` menguji estimasi kuota simulasi, audit sehat dan duplikasi/review yatim, benchmark terisolasi, cleanup, koleksi utama tidak berubah, serta CSV 10.000 melalui UI pada profil uji. `python tests/indexeddb_smoke.py` dan `python tests/indexeddb_games.py` menguji regresi. Hasil terakhir pada `docs/STORAGE_BENCHMARK.json`. Browser sandbox menolak navigasi origin sehingga seluruh transaksi memakai simulator; ukuran kuota di screenshot adalah fixture. Pengujian native Chrome/Safari/Firefox/mobile dan offline PWA masih diperlukan. Untuk uji native, buka situs HTTPS, jalankan benchmark, unduh laporan JSON; cek hasil dan backup. Batas impor tetap 10.000 baris per batch / 20 MB per file. Target 25.000/50.000 belum disertifikasi. Database master tetap di arsip, seed tidak berubah.
