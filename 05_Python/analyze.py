from pathlib import Path
import duckdb,pandas as pd
root=Path(__file__).resolve().parents[1]
out=root/'03_Results'
b,a=[pd.read_csv(root/'02_Raw_Data'/(f+'.csv')) for f in ['budget','actual']]
keys=['period','region']
assert len(b)==36 and not b.duplicated(keys).any() and len(a)==a.entry.nunique()==144
assert all(not df.isna().any().any() for df in (a,b))
assert set(map(tuple,b[keys].values))=={(m,r) for m in range(1,13) for r in ('East','West','Central')}
assert a.groupby(keys).size().eq(4).all() and set(map(tuple,a[keys].values))==set(map(tuple,b[keys].values))
db=duckdb.connect()
db.register('budget',b);db.register('actual',a)
c=db.sql((root/'04_SQL/bridge.sql').read_text()).df()
nums=list(c.columns[3:])
c[nums]=c[nums].astype('int64')
c['variance']=c.actual_profit-c.plan_profit
assert (c.variance==c[nums[4:]].sum(axis=1)).all()
z=b.set_index(keys);v=a.groupby(keys).sum(numeric_only=True)
t=c.set_index(keys)
for key,series in {'plan_sales':z.units*z.price,'actual_sales':v.sales,'plan_profit':z.units*(z.price-z.unit_cost)-z.overhead,'actual_profit':v.sales-v.fulfillment-v.overhead}.items():
    pd.testing.assert_series_equal(t[key],series.sort_index(),check_names=False)
c.to_csv(out/'bridge.csv',index=False)
for k in ['qtr','region','period']:
    g=c.groupby(k).sum(numeric_only=True)[nums+['variance']]
    g.to_csv(out/(k+'.csv'))
    if k=='qtr':
        sql="""WITH quarterly(q,ps,acs,pp,ap,vol,pricing,unit_costs,overheads) AS (SELECT * FROM VALUES
"""+',\n'.join(str(tuple(r)) for r in g[nums].itertuples(name=None))+"""
)
SELECT COALESCE(q,'Year') AS period_name,SUM(ps) AS plan_sales,SUM(acs) AS sales,
SUM(pp) AS plan_profit,SUM(ap) AS profit,SUM(ap-pp) AS gap,
SUM(ABS(ap-pp-vol-pricing-unit_costs-overheads)) AS residual
FROM quarterly GROUP BY ROLLUP(q) ORDER BY 1;"""
        (root/'06_Snowflake/Check.sql').write_text(sql)
        print(db.sql(sql).df().to_string(index=False))
print(c[nums+['variance']].sum())
template=root/'05_Python/template.html'
(root/'Dashboard.html').write_text(template.read_text(encoding='utf8').replace('ROWS_HERE',c.to_json(orient='records')),encoding='utf8')
