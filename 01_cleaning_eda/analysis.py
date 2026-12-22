"""Project A. Reproduce cleaning, EDA, and derived BI data from UCI Online Retail."""
from pathlib import Path
import argparse, json, zipfile, urllib.request
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://archive.ics.uci.edu/static/public/352/online+retail.zip'
START, END = '2010-12-01', '2011-12-01'
def load_data(path=None):
    if path:
        return pd.read_excel(path, dtype={'InvoiceNo':str,'StockCode':str})
    raw_path = ROOT / 'data' / 'raw' / 'Online Retail.xlsx'
    if not raw_path.exists():
        raw_path.parent.mkdir(parents=True, exist_ok=True)
        zip_path = raw_path.parent / 'online_retail.zip'
        urllib.request.urlretrieve(URL, zip_path)
        with zipfile.ZipFile(zip_path) as z:
            with z.open('Online Retail.xlsx') as origin, raw_path.open('wb') as dest:
                dest.write(origin.read())
    return pd.read_excel(raw_path,dtype={'InvoiceNo':str,'StockCode':str})

def clean(raw):
    stages = []
    def record(label, frame):
        previous = stages[-1]['remaining'] if stages else len(raw)
        stages.append({'step':label,'removed':previous-len(frame),'remaining':len(frame)})
    record('Data asli UCI', raw)
    data = raw.drop_duplicates().copy()
    record('Hapus duplikasi identik (seluruh kolom)',data)
    data = data.loc[data.InvoiceDate.ge(START)&data.InvoiceDate.lt(END)].copy()
    record('Pilih 12 bulan penuh',data)
    data = data.loc[~data.InvoiceNo.str.upper().str.startswith('C')].copy()
    record('Keluarkan invoice pembatalan (C)',data)
    data = data.loc[data.Quantity.gt(0)&data.UnitPrice.gt(0)].copy()
    record('Syarat kuantitas dan harga positif',data)
    data['StockCode'] = data.StockCode.str.strip().str.upper()
    data = data.loc[data.StockCode.str.fullmatch(r'\d{5}[A-Z]*',na=False)].copy()
    record('Pilih kode barang 5 digit (+ sufiks huruf)',data)
    # Standardize inconsistent product descriptions: most frequent observed name, deterministic tie-break.
    data['Description'] = data.Description.str.strip().str.upper()
    name_map = (data.dropna(subset=['Description']).groupby(['StockCode','Description']).size()
                .rename('n').reset_index().sort_values(['StockCode','n','Description'],ascending=[True,False,True])
                .drop_duplicates('StockCode').set_index('StockCode').Description)
    data['Product'] = data.StockCode.map(name_map).fillna('UNKNOWN PRODUCT')
    data['Country'] = data.Country.str.strip()
    data['Month'] = data.InvoiceDate.dt.strftime('%Y-%m')
    data['Day'] = data.InvoiceDate.dt.day_name()
    data['SalesGBP'] = data.Quantity * data.UnitPrice
    data = data[['InvoiceNo','InvoiceDate','Month','Day','StockCode','Product','Country','Quantity','UnitPrice','SalesGBP']]
    assert len(data) >= 1000 and not data.isna().any().any()
    assert (data.Quantity>0).all() and (data.UnitPrice>0).all()
    assert (data.groupby('InvoiceNo').Month.nunique()==1).all()
    assert (data.groupby('InvoiceNo').Country.nunique()==1).all()
    return data, pd.DataFrame(stages)

def analyze(d, audit, raw):
    out = ROOT/'01_cleaning_eda'; charts=out/'charts'
    charts.mkdir(parents=True,exist_ok=True)
    d.to_csv(ROOT/'data'/'retail_clean.csv.gz',index=False,compression={'method':'gzip','mtime':0},float_format='%.6f')
    audit.to_csv(out/'cleaning_log.csv',index=False)
    raw.isna().sum().rename('missing_rows').to_csv(out/'missing_values.csv')
    month=d.groupby('Month').agg(sales=('SalesGBP','sum'),orders=('InvoiceNo','nunique'),units=('Quantity','sum')).reset_index()
    country=d.groupby('Country').agg(sales=('SalesGBP','sum'),orders=('InvoiceNo','nunique'),units=('Quantity','sum')).sort_values('sales',ascending=False).reset_index()
    prod=d.groupby(['StockCode','Product']).agg(sales=('SalesGBP','sum'),units=('Quantity','sum')).sort_values('sales',ascending=False).reset_index()
    days=d.groupby('Day').agg(sales=('SalesGBP','sum'),orders=('InvoiceNo','nunique')).reindex(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']).fillna(0).reset_index()
    # Distinct invoices belong to exactly one country and month (validated in clean()).
    bi = d.groupby(['Month','Country']).agg(SalesGBP=('SalesGBP','sum'),Orders=('InvoiceNo','nunique'),Units=('Quantity','sum'),Lines=('InvoiceNo','size')).reset_index()
    assert abs(bi.SalesGBP.sum()-d.SalesGBP.sum())<0.001 and bi.Orders.sum()==d.InvoiceNo.nunique()
    bi['Month']=bi.Month+'-01'
    bi.to_csv(ROOT/'03_dashboard'/'dashboard_data.csv',index=False,float_format='%.6f')
    for df,n in [(month,'monthly'),(country,'country'),(prod,'products'),(days,'weekday')]:
        df.to_csv(out/f'{n}_summary.csv',index=False,float_format='%.6f')
    # Charts: readable and consistent.
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#d9c5b4','axes.labelcolor':'#60443d','xtick.color':'#60443d','ytick.color':'#60443d','figure.facecolor':'#fffdf8','axes.facecolor':'#fffdf8','text.color':'#342121','axes.titleweight':'bold'})
    ink='#722735'; accent='#b94d4e'; grey='#ead9c7'
    def fmt(v,p): return f'£{v/1000:,.0f}k'
    def save(fig, n):
        fig.tight_layout(pad=2)
        fig.savefig(charts/n,dpi=140,bbox_inches='tight')
        plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,4.4)); ax.bar(month.Month,month.sales,color=[accent if v==month.sales.max() else ink for v in month.sales]);ax.set(title='Penjualan barang per bulan',ylabel='Penjualan bruto (GBP)',xlabel='Bulan');ax.yaxis.set_major_formatter(FuncFormatter(fmt));ax.tick_params(axis='x',rotation=40);ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True);save(fig,'01_penjualan_bulanan.png')
    def hbar(df,cat,metric,title,xlabel,file,currency=False):
        fig,ax=plt.subplots(figsize=(10,5)); df=df.iloc[::-1]; ax.barh(df[cat].map(lambda x: x[:45]),df[metric],color=accent);ax.set(title=title,xlabel=xlabel);ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
        if currency: ax.xaxis.set_major_formatter(FuncFormatter(fmt))
        else: ax.xaxis.set_major_formatter(FuncFormatter(lambda v,p:f'{v:,.0f}'))
        save(fig,file)
    hbar(country.head(8),'Country','sales','8 negara dengan penjualan terbesar','Penjualan bruto (GBP)','02_negara_teratas.png',True)
    hbar(prod.head(8),'Product','sales','8 produk dengan penjualan terbesar','Penjualan bruto (GBP)','03_produk_nilai.png',True)
    hbar(prod.nlargest(8,'units'),'Product','units','8 produk dengan volume terbesar','Unit terjual','04_produk_volume.png')
    fig,ax=plt.subplots(figsize=(10,4.4));ax.bar(days.Day,days.orders,color=[accent if v==days.orders.max() else ink for v in days.orders]);ax.set(title='Jumlah invoice per hari dalam minggu',ylabel='Invoice unik',xlabel='Hari');ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True);save(fig,'05_invoice_harian.png')
    fig,ax=plt.subplots(figsize=(10,4.4));a=month.sales/month.orders;ax.plot(month.Month,a,color=accent,marker='o',linewidth=2.5);ax.set(title='Rata-rata nilai invoice per bulan',ylabel='GBP/invoice',xlabel='Bulan');ax.tick_params(axis='x',rotation=40);ax.grid(axis='y',alpha=.18);save(fig,'06_aov_bulanan.png')
    stats={'raw_rows':len(raw),'clean_rows':len(d),'removed':len(raw)-len(d),'gross_gbp':float(d.SalesGBP.sum()),'orders':int(d.InvoiceNo.nunique()),'units':int(d.Quantity.sum()),'aov':float(d.SalesGBP.sum()/d.InvoiceNo.nunique()),'products':int(d.StockCode.nunique()),'countries':int(d.Country.nunique()),'missing_customer_raw':int(raw.CustomerID.isna().sum()),'missing_desc_raw':int(raw.Description.isna().sum()),'missing_customer_kept':int(raw.loc[d.index,'CustomerID'].isna().sum()),'month':month.to_dict('records'),'country':country.head(8).to_dict('records'),'product_sales':prod.head(8).to_dict('records'),'product_units':prod.nlargest(8,'units').to_dict('records'),'weekday':days.to_dict('records'),'audit':audit.to_dict('records')}
    (out/'summary.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False),encoding='utf-8')
    print(json.dumps(stats,indent=2,ensure_ascii=False))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--xlsx');p.add_argument('--pickle',help='Optional local raw cache for speed');args=p.parse_args()
    raw=pd.read_pickle(args.pickle) if args.pickle else load_data(args.xlsx)
    cleaned,audit=clean(raw)
    analyze(cleaned,audit,raw)
