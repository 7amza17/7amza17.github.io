# VocabNesia V3.0.1 beta
Learn. Play. Remember.

Buka `index.html` pada browser yang mendukung JavaScript. Untuk PWA gunakan `python -m http.server 8000` dari folder ini lalu buka http://localhost:8000; instalasi browser dan cache offline perlu HTTPS/localhost. Tidak ada npm atau API key. Enam game, 3.064 entri, XP, level, streak, achievement, tambah kata, search, audio browser, backup JSON/CSV. Database SQLite ada di `data/` untuk administrasi; web memakai seed tertanam. Ekspor backup V2 terlebih dahulu sebelum migrasi. Data browser tersimpan pada origin yang sama; pindah domain/perangkat memerlukan backup. Jangan publikasikan backup pribadi.

## Deploy GitHub Pages
1. Pastikan GitHub App ChatGPT diberi akses organisasi VocabNesia dan repository tujuan. Buat repository `vocabnesia.github.io` jika belum ada; jangan timpa repository yang sudah memiliki data tanpa review.
2. Ekstrak ZIP. Upload semua isi folder proyek ke root branch main (termasuk `.nojekyll`, manifest, assets, sw.js), commit. Untuk rilis publik periksa izin penggunaan dataset terlebih dahulu.
3. Settings > Pages > Build and deployment > Deploy from a branch > main / (root) > Save.
4. Verifikasi alamat yang GitHub tampilkan, status deployment, smoke test dan offline. Target URL `https://vocabnesia.github.io/` belum terverifikasi.

Dokumentasi: `docs/BLUEPRINT.md`, `docs/BRAND_GUIDELINES.md`, `docs/data-audit.json`, `docs/QA.md`. VocabNesia adalah platform independen untuk pembelajaran kosakata bahasa Inggris secara umum. Label koleksi akademik dan sumber bacaan disederhanakan di aplikasi; rujukan asli tetap berada di arsip master Google Drive dan belum diverifikasi independen. ID internal dan kunci penyimpanan versi lama dipertahankan untuk kompatibilitas progres.
