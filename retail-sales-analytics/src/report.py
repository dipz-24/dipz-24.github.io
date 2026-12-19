from pathlib import Path
import duckdb
db=duckdb.connect()
q=db.execute
q("create table raw as select * from read_csv_auto('data/processed/sales_all.csv', sample_size=-1)")
q("""create view combined as select * exclude(sheet_year) from raw where sheet_year=(select min(sheet_year) from raw)
union all
(select * exclude(sheet_year) from raw where sheet_year=(select max(sheet_year) from raw)
except all select * exclude(sheet_year) from raw where sheet_year=(select min(sheet_year) from raw))""")
q("create table sales_all as select * from combined")
q("create table sales_clean as select * from sales_all where is_cancellation=0 and quantity>0 and unit_price>0")
for table in ('raw','sales_all'):
 print(table,q(f"select count(*),sum(revenue),sum(revenue) filter(country='United Kingdom')/sum(revenue) from {table} where is_cancellation=0 and quantity>0 and unit_price>0").fetchone())
print(q("select count(*) from sales_all").fetchone())
for p in sorted(Path('sql').glob('*.sql')):
 q('create table result'+p.stem[:2]+' as '+p.read_text())
 print(p,q('select * from result'+p.stem[:2]+' limit 2').fetchall())
print(q('select sum(monetary) filter(frequency>1)/sum(monetary),sum(monetary)/(select sum(revenue) from sales_clean) from result05').fetchone())
for n in ['01','02','03','04','06','07','08']:
 q(f"copy result{n} to 'results/{n}.csv' (header)")
