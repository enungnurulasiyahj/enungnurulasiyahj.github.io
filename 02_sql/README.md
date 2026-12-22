# B. Analisis SQL Penjualan Retail

Tujuan: menjawab delapan pertanyaan bisnis secara terstruktur menggunakan SQLite. Sumber: Chen, D. (2015), [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail), DOI https://doi.org/10.24432/C5BW33; [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Menggunakan 497.752 baris hasil Proyek A, periode Des 2010–Nov 2011. Nilai bruto barang dalam GBP (bukan neto/laba).

## Struktur database
- **countries**: country_id (PK), country (unik)
- **products**: stock_code (PK), product (nama standar)
- **sales**: line_id (PK), invoice_no, invoice_date, month, weekday, stock_code (FK), country_id (FK), quantity, unit_price, sales_gbp
- Relasi: countries 1:N sales; products 1:N sales. Satu invoice memiliki beberapa baris, sehingga invoice dihitung dengan COUNT(DISTINCT invoice_no).

## Jalankan SQL
1. Pastikan Python dan pandas sudah terinstal serta data CSV gzip ada.
2. Jalankan `python 02_sql/build_and_run.py` dari folder utama.
3. Buka `02_sql/retail.sqlite` di DB Browser for SQLite. Alternatif tanpa menjalankan Python: ekstrak [retail_database.zip](retail_database.zip) untuk menggunakan database yang sudah dibuat.
4. Buka [queries.sql](queries.sql), salin setiap query ke tab Execute SQL, jalankan.
5. Semua hasil asli tersimpan dalam CSV.

## 8 pertanyaan, hasil dan interpretasi

| No | Pertanyaan | Teknik | Hasil dan interpretasi |
|---|---|---|---|
| 1 | Berapa total penjualan, invoice, unit, dan AOV? | SUM, COUNT DISTINCT | £9.632.333,24; 18.957 invoice; 5.248.634 unit; AOV £508,11. Ini baseline kinerja. [Hasil](results/Q01.csv) |
| 2 | Bulan tertinggi? | GROUP BY, ORDER BY | November 2011 (£1.452.112,69); alokasikan persediaan sebelum puncak. [Hasil](results/Q02.csv) |
| 3 | Negara penyumbang terbesar? | JOIN, GROUP BY, subquery | United Kingdom 84,64% (£8.152.768,18), Netherlands 2,83%. Risiko konsentrasi pasar perlu dipantau. [Hasil](results/Q03.csv) |
| 4 | Produk dengan penjualan terbesar? | JOIN, GROUP BY | Regency Cakestand 3 Tier, £168.162,42; prioritaskan ketersediaan dan margin. [Hasil](results/Q04.csv) |
| 5 | Produk dengan volume terbesar? | JOIN, GROUP BY | Medium Ceramic Top Storage Jar, 77.826 unit; pantau kecepatan pengisian ulang stok. [Hasil](results/Q05.csv) |
| 6 | Hari dengan invoice terbanyak? | GROUP BY, COUNT DISTINCT | Kamis, 3.968 invoice; evaluasi penjadwalan staf. [Hasil](results/Q06.csv) |
| 7 | Negara dengan AOV tertinggi (≥30 invoice)? | CTE, JOIN, HAVING | Netherlands £3.024,01 dari 90 invoice; jumlah invoice lebih sedikit daripada Inggris. Periksa pola pembelian grosir dan biaya sebelum ekspansi. [Hasil](results/Q07.csv) |
| 8 | Bulan di atas rata-rata penjualan? | CTE, subquery | Rata-rata £802.694,44. September, Oktober, November di atas rata-rata. November 80,90% di atas rata-rata. [Hasil](results/Q08.csv) |

## Kesimpulan dan rekomendasi
Kinerja terkonsentrasi pada Inggris dan tiga bulan akhir. Pisahkan evaluasi nilai penjualan, volume, serta AOV karena masing-masing menjawab kebutuhan operasional yang berbeda. Gunakan temuan sebagai hipotesis perencanaan (bukan bukti kausal).
Seluruh query dieksekusi terhadap basis data SQLite, dan total hasil Q01 telah direkonsiliasi dengan Proyek A. Database dibangun ulang dari sumber bersih agar file besar tidak perlu dimasukkan ke GitHub.
