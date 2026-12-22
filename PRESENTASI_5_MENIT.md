# Naskah presentasi 5 menit — Enung Nurul Asiyah J

**0:00–0:35 — Pembukaan**  
Halo, saya Enung Nurul Asiyah J. Pada portofolio ini saya menggunakan data retail untuk menunjukkan proses mulai dari data mentah, pembersihan, analisis menggunakan Python dan SQL, sampai penyajian dashboard. Proyek unggulan saya adalah Cleaning & EDA karena kualitas data menentukan ketepatan analisis berikutnya.

**0:35–1:25 — Dataset dan metode**  
Dataset berasal dari UCI Machine Learning Repository dengan lisensi CC BY 4.0. Jumlah awalnya 541.909 baris transaksi. Saya membatasi data menjadi 12 bulan lengkap, Desember 2010 sampai November 2011. Saya menghapus duplikasi identik, pembatalan, kuantitas dan harga yang tidak positif, serta kategori kode non-standar. Nama barang diseragamkan berdasarkan nama yang paling sering muncul. CustomerID tidak diperlukan untuk analisis ini, sehingga tidak digunakan. Hasilnya 497.752 baris bersih.

**1:25–2:30 — Temuan utama**  
Total penjualan bruto barang mencapai £9,63 juta dengan 18.957 invoice dan rata-rata nilai invoice £508,11. Grafik bulanan menunjukkan November sebagai bulan dengan nilai terbesar, yaitu £1,45 juta. September hingga November menyumbang 37,21% penjualan selama periode penelitian. Pasar Inggris menyumbang 84,64%, sehingga ketergantungan pada satu pasar perlu dipantau.

**2:30–3:25 — Insight produk**  
Produk Regency Cakestand 3 Tier mencatat nilai penjualan tertinggi £168.162,42. Produk dengan jumlah unit tertinggi justru Medium Ceramic Top Storage Jar, sebanyak 77.826 unit. Perbedaan ini menunjukkan perlunya strategi pengelolaan stok yang berbeda antara produk berdasarkan nilai dan produk berdasarkan volume.

**3:25–4:15 — Proyek SQL dan dashboard**  
Data bersih yang sama saya gunakan untuk membuat database SQLite dan menjawab delapan pertanyaan bisnis. JOIN menggabungkan tabel penjualan dengan produk atau negara, GROUP BY merangkum berdasarkan kelompok, dan CTE membandingkan penjualan setiap bulan dengan rata-rata. Dashboard meringkas empat KPI dan menyediakan filter bulan serta negara agar pengguna dapat memeriksa kondisi sesuai kebutuhan.

**4:15–5:00 — Rekomendasi dan refleksi**  
Rekomendasi saya adalah meninjau kebutuhan stok dan tenaga operasional sebelum periode penjualan tinggi, mempertahankan kualitas layanan pasar Inggris, dan menilai produk menggunakan nilai serta volume. Analisis belum memasukkan retur, biaya, atau margin, jadi nilai ini bukan laba dan pola satu tahun tidak bisa dianggap pasti terulang. ChatGPT membantu kode, dokumentasi, dan materi awal. Saya perlu meninjau serta menjalankan kembali analisis agar memahami setiap keputusan. Terima kasih.

## Persiapan tanya jawab
- Mengapa CustomerID kosong tidak dibuang? Karena analisis penjualan tidak membutuhkan identitas pelanggan; membuangnya dapat mengurangi cakupan nilai transaksi.
- Kenapa transaksi negatif dibuang? Fokus proyek adalah nilai bruto barang positif, bukan penjualan netto.
- Apa beda baris dan invoice? Satu invoice dapat berisi beberapa produk, sehingga jumlah invoice menggunakan COUNT DISTINCT.
- Apa beda revenue dan profit? Revenue adalah penjualan, profit membutuhkan biaya. Angka di sini adalah nilai bruto barang sesuai definisi dan filter.
- Kenapa Desember 2011 tidak dihitung? Data hanya mencapai tanggal 9; dibandingkan dengan bulan lengkap akan menyesatkan.
- Kenapa metode JOIN diperlukan? Untuk membawa nama produk/negara dari tabel dimensi berdasarkan kunci.
- Bagaimana validasi hasil? Total Python, SQL, dan agregat dashboard direkonsiliasi; hasil Q01 sama dengan KPI seluruh data.
