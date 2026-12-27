"""An illustrative distributor. Integer USD amounts, no external data."""
import csv,random
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'02_Raw_Data'
rng=random.Random(710)
plans=[]; postings=[]
for month in range(1,13):
    for region,base_units,price,cost,oh in [('East',3600,145,86,128000),('West',2800,155,89,109000),('Central',2400,140,82,83000)]:
        qty=base_units*[90,88,96,100,102,98,96,104,106,112,122,130][month-1]//100
        plans.append([month,region,qty,price,cost,oh])
        change={'East':9,'West':-3,'Central':5}[region]+rng.randint(-4,5)
        aq=round(qty*(100+change)/100)
        for part in range(4):
            q=aq//4+int(part<aq%4)
            discount={'East':4,'West':-2,'Central':1}[region]+rng.randint(-2,2)
            extra=(4 if 7<=month<=9 else 1)+rng.randint(-1,2)
            fixed=oh//4+rng.randint(-900,1100)+(2500 if month==9 and region=='West' else 0)
            postings.append([len(postings)+1,month,region,q,q*(price-discount),q*(cost+extra),fixed])
for name,header,rows in [('budget','period region units price unit_cost overhead',plans),('actual','entry period region units sales fulfillment overhead',postings)]:
    with (base/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(header.split());w.writerows(rows)
