# C. Dashboard Interaktif — Retail Sales Overview

## Pesan utama
Siapkan kapasitas menghadapi puncak penjualan sambil menjaga pasar inti.
Dashboard web yang berfungsi tersedia melalui [docs/dashboard.html](../docs/dashboard.html). Dataset ringkas [dashboard_data.csv](dashboard_data.csv) siap langsung diunggah ke Looker Studio. Dashboard web adalah versi pendamping, bukan pengganti platform BI yang diwajibkan tugas.

## Data dan definisi
Setiap baris mewakili satu kombinasi bulan × negara. Kolom:
- Month: tanggal awal bulan (YYYY-MM-DD).
- Country: nama negara/wilayah sebagaimana data sumber.
- SalesGBP: jumlah kuantitas × harga unit transaksi barang yang valid.
- Orders: jumlah invoice unik pada kombinasi bulan-negara; tiap invoice hanya berada pada satu bulan dan negara, sehingga aman dijumlahkan.
- Units: total unit; Lines: jumlah baris transaksi valid.
AOV = SUM(SalesGBP)/SUM(Orders).
Sumber: Chen, D. (2015), [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail), DOI https://doi.org/10.24432/C5BW33, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); transformasi dijelaskan di Proyek A. Periode Des 2010–Nov 2011.

## Langkah publikasi Looker Studio (satu halaman)
1. Login di https://lookerstudio.google.com/ dengan akun Google.
2. Buat report baru. Pilih konektor File Upload (atau upload CSV ke Google Sheets lalu gunakan konektor Google Sheets), unggah `dashboard_data.csv`.
3. Atur tipe Month sebagai Date, Country sebagai Text, metrik SalesGBP/Orders/Units/Lines sebagai Number dengan agregasi SUM.
4. Tambah calculated field AOV dengan formula `SUM(SalesGBP)/SUM(Orders)` (format Currency GBP).
5. Buat empat scorecard: SUM(SalesGBP) (GBP), SUM(Orders), SUM(Units), dan AOV (GBP).
6. Buat time series: Dimension Month, metric SUM(SalesGBP); sort Month ascending. Format poros GBP.
7. Buat horizontal bar chart: Country, SUM(SalesGBP), urut menurun, batasi 8 negara jika diperlukan. Tambahkan tabel Month, SUM(Orders), SUM(Units), dan AOV sebagai detail.
8. Buat dua drop-down list: Country dan Month (atau Date range control awal Desember 2010 hingga akhir November 2011). Pastikan keduanya memengaruhi scorecard dan chart pada halaman yang sama.
9. Tambah kotak rekomendasi: “Siapkan stok dan kapasitas sebelum September; pertahankan layanan pasar Inggris; gunakan data biaya dan margin sebelum ekspansi.”
10. Atur Share > Manage access > Anyone with the link can view (jika akun mengizinkan). Gunakan kredensial pemilik jika perlu dan diperbolehkan, agar pembaca tidak harus mengakses sumber sendiri. Salin tautan report dan uji dari jendela Incognito tanpa login.
11. Cek kondisi tanpa filter: £9.632.333,24; 18.957 invoice; 5.248.634 unit; AOV £508,11. Filter United Kingdom: £8.152.768,18, 17.157 invoice, 4.353.216 unit, AOV £475,19. Jika berbeda, periksa agregasi serta tipe kolom.

## Kesimpulan
September–November mencakup 37,21% penjualan. November merupakan bulan tertinggi (£1,45 juta). Inggris menyumbang 84,64% penjualan. Rekomendasi: evaluasi kebutuhan persediaan dan kapasitas sebelum periode tinggi serta diversifikasi pasar secara bertahap. Pola satu periode bukan prediksi pasti.
