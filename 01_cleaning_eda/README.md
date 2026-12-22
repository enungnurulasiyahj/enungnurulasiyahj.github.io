# A. Cleaning & Exploratory Data Analysis (EDA)

## Tujuan
Mengetahui kapan penjualan barang paling tinggi, negara dan produk yang paling dominan, serta kapan beban transaksi meningkat. Dataset asli terdiri dari 541.909 baris transaksi dengan tanggal 1 Desember 2010–9 Desember 2011. Analisis dibatasi pada 12 bulan lengkap: Desember 2010 sampai November 2011.

Sumber: Daqing Chen (2015), [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail), DOI: https://doi.org/10.24432/C5BW33. Lisensi [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Dataset diadaptasi melalui cleaning dan agregasi.

## Langkah 1 — Data cleaning
| Tahap berurutan | Dikeluarkan | Sisa |
|---|---:|---:|
| Data asli | 0 | 541.909 |
| Duplikasi identik pada semua kolom | 5.268 | 536.641 |
| Di luar 12 bulan penuh | 25.246 | 511.395 |
| Invoice dimulai C (batal) | 8.892 | 502.503 |
| Kuantitas atau harga ≤ 0 | 2.458 | 500.045 |
| Kode bukan pola lima digit + sufiks huruf opsional | 2.293 | **497.752** |

- Tipe tanggal sudah datetime, kode invoice dan produk diperlakukan sebagai teks.
- Data asli memiliki 135.080 CustomerID dan 1.454 Description yang kosong. CustomerID tidak digunakan (tidak membuang transaksi yang masih valid untuk analisis penjualan). Nama produk distandarkan menjadi deskripsi paling sering muncul per kode. Data final tidak memiliki nilai kosong pada kolom analisis.
- Pembatasan pola kode barang digunakan sebagai definisi praktis untuk memisahkan barang berkode reguler dari biaya atau kode khusus; sebagian kode barang non-standar bisa ikut terbuang.
- Membuat SalesGBP = Quantity × UnitPrice, Month (YYYY-MM), Day (nama hari). Harga asli dalam GBP, tidak dikonversi.
- Data bersih menyisakan 91,85% baris awal. Audit tersedia di [cleaning_log.csv](cleaning_log.csv), pemeriksaan null di [missing_values.csv](missing_values.csv), data di [retail_clean.csv.gz](../data/retail_clean.csv.gz).

## Langkah 2 — Ringkasan metrik
| Metrik | Hasil |
|---|---:|
| Penjualan bruto barang | £9.632.333,24 |
| Invoice unik | 18.957 |
| Unit terjual | 5.248.634 |
| AOV (penjualan ÷ invoice unik) | £508,11 |
| Kode produk unik setelah normalisasi | 3.789 |
| Negara/wilayah menurut kategori sumber | 38 |

## Langkah 3 — Enam visualisasi dan insight

### 1. Penjualan bulanan
![Penjualan bulanan](charts/01_penjualan_bulanan.png)
November 2011 mencapai £1.452.112,69, naik 31,61% dibanding Oktober. September–November menyumbang 37,21% penjualan selama periode analisis. Persiapkan stok dan kapasitas operasional sebelum periode tersebut, tetapi validasi pola pada tahun lain sebelum menjadikannya prediksi musiman.

### 2. Negara/wilayah dengan penjualan terbesar
![Negara teratas](charts/02_negara_teratas.png)
United Kingdom menyumbang £8.152.768,18 atau 84,64% penjualan. Netherlands berada di urutan kedua (£272.161,32). Pertahankan layanan di pasar inti dan uji ekspansi di negara lain secara terukur.

### 3. Produk berdasarkan nilai penjualan
![Produk berdasarkan nilai](charts/03_produk_nilai.png)
Regency Cakestand 3 Tier (22423) menghasilkan penjualan tertinggi, £168.162,42. Prioritaskan ketersediaan produk ini, sambil mengevaluasi biaya dan margin sebelum menentukan promosi.

### 4. Produk berdasarkan volume unit
![Produk berdasarkan volume](charts/04_produk_volume.png)
Medium Ceramic Top Storage Jar (23166) memiliki 77.826 unit, volume tertinggi. Produk terbanyak unit berbeda dari produk tertinggi nilai. Pisahkan strategi pengelolaan stok berdasarkan volume dan nilai.

### 5. Invoice menurut hari
![Invoice menurut hari](charts/05_invoice_harian.png)
Kamis memiliki invoice tertinggi (3.968); Sabtu tidak memiliki invoice tercatat. Jadwalkan kapasitas proses lebih tinggi untuk Kamis, dan periksa jam operasi serta kelengkapan pencatatan sebelum menafsirkan nol Sabtu sebagai tidak adanya permintaan.

### 6. Rata-rata nilai invoice menurut bulan
![AOV menurut bulan](charts/06_aov_bulanan.png)
Januari 2011 mencatat AOV tertinggi £620,13, sedangkan November tertinggi dalam total penjualan. Besaran invoice dan total penjualan mencerminkan aspek yang berbeda. Pantau keduanya dalam evaluasi promosi.

## Langkah 4 — Rekomendasi dan keterbatasan
1. Review penjualan mingguan dan kapasitas stok menjelang September, lalu uji apakah kenaikan berulang pada tahun lain.
2. Kelola stok produk berpenjualan dan bervolume tinggi dengan prioritas berbeda. Gunakan biaya dan margin jika data tersedia.
3. Jaga pasar Inggris dan selidiki pasar Netherlands dari segi biaya kirim, volume B2B, serta permintaan.
Keterbatasan: transaksi pembatalan, retur, harga nol, dan kode non-standar dikecualikan; hasil mencerminkan penjualan bruto barang, bukan keuntungan bersih. Duplikasi identik dihapus sebagai asumsi kualitas data; baris identik dapat saja merupakan transaksi sah. Tidak ada data biaya, stok, promosi, atau tahun lain untuk menyimpulkan penyebab dan pola musiman jangka panjang.

## Reproduksi
Jalankan dari folder utama: `python 01_cleaning_eda/analysis.py`. Nominal dihitung langsung menggunakan pandas dari dataset asli. Detail script: [analysis.py](analysis.py).
