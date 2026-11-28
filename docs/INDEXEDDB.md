# VocabNesia V3.2 — IndexedDB foundation

## Cara migrasi
1. Pada versi lama, ekspor cadangan JSON dari menu Data. Simpan pada perangkat pribadi.
2. Buka kembali URL yang sama (`https://vocabnesia.github.io/`) dan muat ulang. Jangan hapus data situs.
3. Pada pembukaan pertama, aplikasi membaca database `VocabNesia` (schema 1). Jika kosong, aplikasi mengambil state localStorage versi sebelumnya (V3 atau V1), memvalidasi, menggabungkan seed bila perlu, dan menyimpan dalam satu transaksi.
4. Salinan localStorage lama tidak dihapus dan tidak lagi diperbarui; jangan menganggapnya cadangan terkini. Pembukaan berikutnya menggunakan IndexedDB, bukan salinan lama.
5. Buka Data → Penyimpanan database. Status **IndexedDB aktif · tersimpan** berarti database siap. Ekspor JSON lagi setelah migrasi dan cek jumlah kosakata, XP, favorit, riwayat impor.

## Skema
| Object store | Key | Value | Index |
|---|---|---|---|
| words | ID kosakata stabil | Kata, arti, kategori, definisi, metadata, personal, favorit | word, category, added |
| reviews | ID kosakata | attempts, correct, streak, due, last | due |
| activity | tanggal lokal | attempts, correct, ids | — |
| meta | state | versi, seedVersion, goal, importHistory, urutan ID, rev | — |

Database master SQLite/CSV/JSON tetap di arsip Drive. Web memakai seed 3.064 entri untuk inisialisasi dan IndexedDB untuk data pengguna. Tidak ada backend atau akun. Tema masih disimpan dalam localStorage yang kecil.

## Konsistensi dan pemulihan
Satu transaksi readwrite untuk perubahan kosakata, review, aktivitas dan metadata. Snapshot dibandingkan dalam memori; hanya record yang berubah ditulis. UI menunggu hasil transaksi, bukan menjanjikan keberhasilan sebelum commit. Pada kegagalan transaksi, state dikembalikan ke snapshot terakhir yang diketahui berhasil. Revisi diperiksa di dalam transaksi untuk mencegah penimpaan oleh tab yang kedaluwarsa; muat ulang tab tersebut. Data rusak atau database tidak dapat diakses: mode hanya baca, ekspor cadangan yang dapat dipulihkan, tidak melakukan overwrite otomatis. Salinan localStorage lama dipertahankan. Simpan backup JSON teratur; IndexedDB bukan cloud backup dan dapat dihapus oleh browser/pengguna.

## Pengembangan selanjutnya
V3.2 adalah fondasi, bukan sertifikasi 50.000 entri. Masih ada pembacaan semua record saat startup, pencarian/filter di memori, perbandingan linear saat menyimpan, batas 10.000 baris per batch dan 20 MB per file import/restore. Uji kapasitas nyata pada Chrome, Safari, Firefox dan mobile; lanjutkan dengan cursor/query index, paginasi database, pemrosesan worker, estimasi kuota, dan persistent storage setelah persetujuan pengguna. Jangan menghapus penyimpanan lama sebelum validasi produksi. Cloud sync, autentikasi dan SRS adaptif tetap di roadmap.

## V3.2.1
Storage Manager dan benchmark terisolasi tersedia di menu Data. Skema database utama tetap 1; tidak ada migrasi tambahan. Lihat `docs/STORAGE_MANAGER.md` untuk cara pakai dan batasan.

## V3.3 — Schema 2
Upgrade versionchange membangun `sortKey`, `categorySort`, `tokens` (multiEntry) dalam wrapper `words` dengan cursor, tanpa mengganti value/ID. Semua store lama dan indeks lama dipertahankan. Transaksi save membangun ulang field indeks hanya untuk record berubah. Prefix query menggunakan indeks; pagination membaca record halaman berdasarkan ID. Substring, startup, state games dan snapshot diff masih menggunakan memori. Lihat `docs/INDEXED_SEARCH.md`; benchmark 25.000 hanya hasil simulasi sampai pengujian native dilakukan.
