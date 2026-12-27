# Reconciliation record

36 distinct monthly regional budgets matched 144 unique entries, four per key. Python checked coverage and missing values. All 36 differences reconciled in whole dollars.

| Effect | Calculation |
|---|---|
| Volume | Change in units times planned unit margin |
| Price | Actual revenue less actual units at planned price |
| Unit cost | Planned fulfillment cost for actual units less actual fulfillment expense |
| Overhead | Planned less actual overhead |

Using actual units for price and cost assigns their interactions with volume to those two effects.

Snowflake returned zero absolute residual for each quarter and the year using the exported quarterly totals. This checks the rollup independently of the raw file join. Power BI Desktop showed $2,682,120 profit and 16.14% margin. Selecting Q3 gave a $111,676 shortfall and 13.96% margin. Clearing Q3 restored the annual margin.

Dashboard logic checks covered all 20 quarter and region combinations for profit gap, regional row count and invalid chart numbers. The two PNGs capture the HTML dashboard.
