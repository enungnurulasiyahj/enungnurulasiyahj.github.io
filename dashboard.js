'use strict';
const rows = RETAIL_DATA;
const $=id=>document.getElementById(id);
const int=new Intl.NumberFormat('id-ID',{maximumFractionDigits:0});
const rupiahStyle=new Intl.NumberFormat('id-ID',{maximumFractionDigits:2,minimumFractionDigits:2});
const money={format:v=>'£'+rupiahStyle.format(v)};
const compact=v=>v>=1000000?'£'+(v/1000000).toFixed(2).replace('.',',')+' jt':v>=1000?'£'+(v/1000).toFixed(1).replace('.',',')+' rb':money.format(v);
const monthLabel=v=>new Intl.DateTimeFormat('id-ID',{month:'short',year:'numeric',timeZone:'UTC'}).format(new Date(v+'T00:00:00Z'));
function group(input,key){const map=new Map();for(const r of input){const n=r[key];if(!map.has(n))map.set(n,{key:n,sales:0,orders:0,units:0});const g=map.get(n);g.sales+=r.SalesGBP;g.orders+=r.Orders;g.units+=r.Units}return [...map.values()]}
function totals(input){return input.reduce((acc,r)=>({sales:acc.sales+r.SalesGBP,orders:acc.orders+r.Orders,units:acc.units+r.Units}),{sales:0,orders:0,units:0})}
const months=[...new Set(rows.map(r=>r.Month))].sort();const countries=[...new Set(rows.map(r=>r.Country))].sort();
for(const m of months){const opt=document.createElement('option');opt.value=m;opt.textContent=monthLabel(m);$('month').append(opt)}
for(const c of countries){const opt=document.createElement('option');opt.value=c;opt.textContent=c;$('country').append(opt)}
function chart(target,arr,label){target.replaceChildren();if(!arr.length){target.textContent='Tidak ada data sesuai filter.';return}let max=Math.max(...arr.map(v=>v.sales),1);for(const g of arr){const line=document.createElement('div');line.className='barrow';const l=document.createElement('span');l.className='label';l.textContent=label(g.key);l.title=l.textContent;const track=document.createElement('div');track.className='track';const fill=document.createElement('div');fill.className='fill';fill.style.width=(100*g.sales/max)+'%';track.append(fill);track.setAttribute('aria-label',l.textContent+': '+money.format(g.sales));const value=document.createElement('span');value.className='amount';value.title=money.format(g.sales);value.textContent=compact(g.sales);line.append(l,track,value);target.append(line)}}
function render(){const selectedMonth=$('month').value, selectedCountry=$('country').value;
 const filtered=rows.filter(r=>(!selectedMonth||r.Month===selectedMonth)&&(!selectedCountry||r.Country===selectedCountry));const t=totals(filtered);
 $('sales').textContent=money.format(t.sales);$('orders').textContent=int.format(t.orders);$('units').textContent=int.format(t.units);$('aov').textContent=t.orders?money.format(t.sales/t.orders):'—';
 const m=group(filtered,'Month').sort((a,b)=>a.key.localeCompare(b.key));const c=group(filtered,'Country').sort((a,b)=>b.sales-a.sales);chart($('monthChart'),m,monthLabel);chart($('countryChart'),c.slice(0,8),x=>x);
 $('details').replaceChildren();for(const r of m){let tr=document.createElement('tr');const vs=[monthLabel(r.key),money.format(r.sales),int.format(r.orders),int.format(r.units),money.format(r.sales/r.orders)];vs.forEach((v,i)=>{let td=document.createElement('td');td.textContent=v;if(i)td.className='num';tr.append(td)});$('details').append(tr)}
 if(!m.length){const tr=document.createElement('tr');const td=document.createElement('td');td.colSpan=5;td.textContent='Tidak ada transaksi pada kombinasi filter ini.';tr.append(td);$('details').append(tr)}
 const strongest=[...m].sort((a,b)=>b.sales-a.sales)[0];$('insight').textContent=t.orders?'Hasil filter: '+int.format(t.orders)+' invoice. Bulan dengan nilai tertinggi: '+monthLabel(strongest.key)+' ('+money.format(strongest.sales)+'). Pasar terbesar dalam pilihan: '+c[0].key+' ('+(100*c[0].sales/t.sales).toFixed(2)+'%).':'Tidak ada transaksi untuk kombinasi tersebut. Ubah bulan atau negara.';
}
$('month').addEventListener('change',render);$('country').addEventListener('change',render);$('reset').addEventListener('click',()=>{$('month').value='';$('country').value='';render()});render();
