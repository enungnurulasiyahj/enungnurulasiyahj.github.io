-- SQLite | Sumber: UCI Online Retail, 1 Des 2010 - 30 Nov 2011
-- Semua nilai penjualan bruto barang dalam GBP (return/biaya lain dikecualikan).
-- Q01 | Berapa total penjualan, invoice, unit dan AOV?
SELECT ROUND(SUM(s.sales_gbp),2) AS sales_gbp,
       COUNT(DISTINCT s.invoice_no) AS orders,
       SUM(s.quantity) AS units,
       ROUND(SUM(s.sales_gbp)/COUNT(DISTINCT s.invoice_no),2) AS aov_gbp
FROM sales s;

-- Q02 | Bulan apa yang paling tinggi penjualannya?
SELECT s.month, ROUND(SUM(s.sales_gbp),2) AS sales_gbp,
       COUNT(DISTINCT s.invoice_no) AS orders
FROM sales s
GROUP BY s.month
ORDER BY sales_gbp DESC;

-- Q03 | Negara mana yang menyumbang penjualan terbesar?
SELECT c.country, ROUND(SUM(s.sales_gbp),2) AS sales_gbp,
       ROUND(100.0*SUM(s.sales_gbp)/(SELECT SUM(sales_gbp) FROM sales),2) AS sales_share_pct
FROM sales s JOIN countries c ON s.country_id=c.country_id
GROUP BY c.country
ORDER BY sales_gbp DESC LIMIT 10;

-- Q04 | Produk mana dengan nilai penjualan terbesar?
SELECT p.stock_code, p.product, ROUND(SUM(s.sales_gbp),2) AS sales_gbp,
       SUM(s.quantity) AS units
FROM sales s JOIN products p ON s.stock_code=p.stock_code
GROUP BY p.stock_code,p.product
ORDER BY sales_gbp DESC,p.stock_code LIMIT 10;

-- Q05 | Produk mana dengan volume unit terbesar?
SELECT p.stock_code,p.product,SUM(s.quantity) AS units,
       ROUND(SUM(s.sales_gbp),2) AS sales_gbp
FROM sales s JOIN products p ON s.stock_code=p.stock_code
GROUP BY p.stock_code,p.product
ORDER BY units DESC,p.stock_code LIMIT 10;

-- Q06 | Hari apa dengan jumlah invoice terbanyak?
SELECT s.weekday,COUNT(DISTINCT s.invoice_no) AS orders,
       ROUND(SUM(s.sales_gbp),2) AS sales_gbp
FROM sales s
GROUP BY s.weekday ORDER BY orders DESC;

-- Q07 | Negara mana yang memiliki rata-rata nilai invoice terbesar? (min. 30 invoice)
WITH invoice_totals AS (
   SELECT country_id,invoice_no,SUM(sales_gbp) AS invoice_sales
   FROM sales GROUP BY country_id,invoice_no
)
SELECT c.country,COUNT(*) AS orders,ROUND(AVG(i.invoice_sales),2) AS aov_gbp
FROM invoice_totals i JOIN countries c ON i.country_id=c.country_id
GROUP BY c.country HAVING COUNT(*)>=30
ORDER BY aov_gbp DESC LIMIT 10;

-- Q08 | Bulan mana berada di atas rata-rata penjualan bulanan?
WITH monthly AS (
  SELECT month,SUM(sales_gbp) AS sales_gbp
  FROM sales GROUP BY month
)
SELECT month,ROUND(sales_gbp,2) AS sales_gbp,
       ROUND((SELECT AVG(sales_gbp) FROM monthly),2) AS avg_monthly_gbp,
       ROUND(100.0*(sales_gbp/(SELECT AVG(sales_gbp) FROM monthly)-1),2) AS above_avg_pct
FROM monthly
WHERE sales_gbp>(SELECT AVG(sales_gbp) FROM monthly)
ORDER BY sales_gbp DESC;
