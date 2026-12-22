# Panduan penyelesaian dan pengumpulan

## 1. Pahami hasil proyek (sudah disiapkan)
Ekstrak ZIP. Buka README.md utama, kemudian README masing-masing proyek. Buka grafik Proyek A, query SQL dan CSV hasil Proyek B, serta dashboard web pada docs/dashboard.html. Tidak perlu instal Python hanya untuk melihat hasil.

## 2. Buat akun GitHub dan repository publik
1. Buka https://github.com/signup dan buat akun pribadi. Jangan membagikan password atau kode verifikasi.
2. Di GitHub, klik profil > Your repositories > New. Nama repo: **username.github.io** (ganti username dengan username akun sendiri). Set Public. Buat repository kosong.
3. Di Windows: ekstrak ZIP, buka folder Portofolio_Data_Analyst. Upload isi folder (bukan ZIP) melalui Add file > Upload files. Pilih README, subfolder 01, 02, 03, data, docs, profile, file lainnya. Jangan unggah data/raw atau file retail.sqlite hasil lokal (script tersedia untuk membuat ulang).
4. Commit dengan pesan "Add three retail analytics projects". Pastikan README tampil dan link ke folder dapat diklik.
5. Buat repo profil tambahan dengan nama PERSIS username GitHub. Salin isi profile/README.md ke README.md repo profil publik. Tambahkan repository portofolio di bawah bagian proyek. Pin repo portofolio ke profil.
6. Aktifkan GitHub Pages dari repo > Settings > Pages > Deploy from a branch > main > /docs > Save. Tunggu hingga terbit, lalu uji https://username.github.io (ganti username sesuai akun).
7. Tambah link repo dan dashboard publik pada README setelah tersedia.

## 3. Selesaikan dashboard wajib pada Looker Studio
Data siap pakai ada dalam 03_dashboard/dashboard_data.csv dan panduan lengkap dalam 03_dashboard/README.md. Login dengan akun Google pribadi, buat report satu halaman, publikasi dengan Anyone with the link. Cek KPI di kondisi tanpa filter. Dashboard web lokal/website berfungsi sebagai demo tambahan tetapi belum merupakan laporan Looker Studio.

## 4. Masukkan tautan di lembar pengumpulan
- Repository: (salin alamat repo GitHub yang benar setelah dibuat).
- Dashboard publik: (salin alamat report Looker Studio setelah dipublikasikan).
- Halaman portofolio: salin URL GitHub Pages yang tampil di Settings > Pages setelah terbit.
- Slide 5 menit: gunakan deck presentasi yang telah disiapkan; latihan dengan naskah PRESENTASI_5_MENIT.md.
- LinkedIn: tambahkan repositori atau website ke Featured bila sudah memiliki akun.

## 5. Checklist sebelum kirim
- [x] 3 proyek (A, B, C) dan README lokal.
- [x] Dataset >1.000 baris; dokumentasi cleaning; 6 grafik dan insight.
- [x] 8 pertanyaan SQL; JOIN, GROUP BY, CTE/subquery; hasil teruji.
- [x] Dashboard web interaktif dan dataset serta langkah membangun Looker Studio.
- [x] Sumber, lisensi dan pernyataan penggunaan AI.
- [ ] Website GitHub Pages publik dan dashboard web sudah diuji.
- [ ] Repo GitHub publik dan profil GitHub.
- [ ] Report Looker Studio publik dan uji akses tanpa login.
- [ ] Pastikan semua tautan aktual ditambahkan, dan cek kembali tanpa login.
- [ ] Tinjau hasil, jalankan ulang kode jika memungkinkan, dan latihan 5 menit. Sesuaikan refleksi sesuai pengalaman sendiri.

## Dokumentasi resmi
- GitHub: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository
- Upload file: https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository
- Data Studio (Looker Studio): https://docs.cloud.google.com/data-studio/upload-csv-files
