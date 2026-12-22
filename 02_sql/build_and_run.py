"""Create a SQLite relational database and run the eight questions."""
from pathlib import Path
import sqlite3, re
import pandas as pd

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
d=pd.read_csv(ROOT/'data'/'retail_clean.csv.gz',dtype={'InvoiceNo':str,'StockCode':str})
db=HERE/'retail.sqlite'
if db.exists(): db.unlink()
con=sqlite3.connect(db)
con.execute('PRAGMA foreign_keys=ON')
con.executescript("""
CREATE TABLE countries (country_id INTEGER PRIMARY KEY, country TEXT UNIQUE NOT NULL);
CREATE TABLE products (stock_code TEXT PRIMARY KEY, product TEXT NOT NULL);
CREATE TABLE sales (
  line_id INTEGER PRIMARY KEY,
  invoice_no TEXT NOT NULL, invoice_date TEXT NOT NULL, month TEXT NOT NULL,
  weekday TEXT NOT NULL, stock_code TEXT NOT NULL REFERENCES products(stock_code),
  country_id INTEGER NOT NULL REFERENCES countries(country_id),
  quantity INTEGER NOT NULL CHECK(quantity>0),
  unit_price REAL NOT NULL CHECK(unit_price>0),
  sales_gbp REAL NOT NULL CHECK(sales_gbp>0)
);
""")
countries=pd.DataFrame({'country':sorted(d.Country.unique())})
countries['country_id']=range(1,len(countries)+1)
countries[['country_id','country']].to_sql('countries',con,if_exists='append',index=False)
d[['StockCode','Product']].drop_duplicates().rename(columns={'StockCode':'stock_code','Product':'product'}).to_sql('products',con,if_exists='append',index=False)
s=d.merge(countries,left_on='Country',right_on='country',validate='many_to_one')
s=s.rename(columns={'InvoiceNo':'invoice_no','InvoiceDate':'invoice_date','Month':'month','Day':'weekday','StockCode':'stock_code','Quantity':'quantity','UnitPrice':'unit_price','SalesGBP':'sales_gbp'})
s[['invoice_no','invoice_date','month','weekday','stock_code','country_id','quantity','unit_price','sales_gbp']].to_sql('sales',con,if_exists='append',index=False,chunksize=10000)
con.executescript("CREATE INDEX sales_month_idx ON sales(month); CREATE INDEX sales_product_idx ON sales(stock_code); CREATE INDEX sales_country_idx ON sales(country_id);")
assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
assert not con.execute('PRAGMA foreign_key_check').fetchall()
assert con.execute('SELECT COUNT(*) FROM sales').fetchone()[0]==len(d)
out=HERE/'results';out.mkdir(exist_ok=True)
queries=re.findall(r'-- Q(\d{2}) \| ([^\n]+)\n(.*?;)',(HERE/'queries.sql').read_text(),re.S)
assert len(queries)==8
for number,question,query in queries:
    result=pd.read_sql_query(query,con)
    result.to_csv(out/f'Q{number}.csv',index=False)
    print(number,question,'\n',result.to_string(index=False),'\n')
    if number=='01':
        assert abs(result.sales_gbp.iloc[0]-d.SalesGBP.sum())<0.01
        assert result.orders.iloc[0]==d.InvoiceNo.nunique()
con.close()
print('All 8 queries executed and database validated.')
