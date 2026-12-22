# Portofolio Data Analyst — Enung Nurul Asiyah J

Portofolio ini menganalisis data transaksi retail online Inggris menggunakan Python, SQLite, dan dashboard interaktif. Fokusnya adalah menemukan pola penjualan barang dan menetapkan prioritas operasional. Periode analisis: **1 Desember 2010–30 November 2011** (12 bulan lengkap).

## Portofolio online
- [Website portofolio](https://enungnurulasiyahj.github.io/)
- [Dashboard interaktif](https://enungnurulasiyahj.github.io/dashboard.html)

## Profil
Mahasiswa yang sedang mengembangkan keterampilan analisis data untuk menjawab pertanyaan bisnis. Kemampuan yang ditunjukkan: data cleaning, EDA, SQL, visualisasi, dashboard, dan komunikasi insight.

## Tiga proyek
| Proyek | Tools | Hasil |
|---|---|---|
| [A. Cleaning & EDA](01_cleaning_eda/README.md) | Python, pandas, Matplotlib | 541.909 baris sumber; 497.752 baris bersih; 6 visualisasi |
| [B. Analisis SQL](02_sql/README.md) | SQLite | 8 pertanyaan bisnis, JOIN, GROUP BY, CTE dan subquery |
| [C. Dashboard](03_dashboard/README.md) | Looker Studio (panduan dan dataset siap impor), dashboard web interaktif | 4 KPI, filter bulan & negara, rekomendasi bisnis |

## Hasil utama
- Penjualan bruto barang **£9.632.333,24** dari **18.957 invoice**; 5.248.634 unit.
- Inggris menyumbang 84,64% nilai penjualan.
- November 2011 merupakan bulan tertinggi, sebesar £1.452.112,69.
- Siapkan stok dan kapasitas proses sebelum periode tinggi, serta evaluasi diversifikasi pasar secara bertahap.

## Sumber, lisensi, dan batasan
Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33  
Sumber: https://archive.ics.uci.edu/dataset/352/online+retail  
Lisensi dataset: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Data diadaptasi melalui pembersihan, pembatasan periode, seleksi barang, standardisasi nama produk, dan agregasi. Tidak menyertakan CustomerID karena tidak digunakan. Tidak mengklaim data sebagai milik pribadi.
Penjualan bruto barang = kuantitas × harga unit dalam GBP; hanya transaksi positif untuk kode barang yang memenuhi aturan. Ini bukan laba atau pendapatan neto karena pembatalan/retur dan biaya terpisah tidak dimasukkan. Data historis satu retailer tidak mewakili pasar retail secara keseluruhan.

## Reproduksi (opsional)
Python 3.10+:
```bash
pip install -r requirements.txt
python 01_cleaning_eda/analysis.py
python 02_sql/build_and_run.py
```
Dataset bersih sudah tersedia berupa CSV gzip. Script A mengunduh data publik asli apabila diperlukan. Script B membangun basis data lokal `retail.sqlite` dari data bersih, lalu menyimpan delapan hasil query. Database dapat dibuka memakai DB Browser for SQLite. Website lokal dapat dibuka melalui `docs/index.html` tanpa install.

## Transparansi penggunaan AI
ChatGPT membantu penyusunan kode, visualisasi, interpretasi awal, dokumentasi, dashboard dan materi presentasi. Analisis dihitung dari data asli, bukan angka rekaan. Sebagai mahasiswa, saya perlu meninjau dan menjalankan ulang pekerjaan, memahami metode, memeriksa temuan, dan menyampaikan refleksi berdasarkan pemahaman saya sendiri.
