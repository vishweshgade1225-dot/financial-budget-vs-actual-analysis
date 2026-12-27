# Why did profit miss budget when sales beat plan?

A financial planning case study for a fictional distributor using synthetic FY2025 data. All amounts are in USD.

| Metric | Budget | Actual | Change |
|---|---:|---:|---:|
| Sales | $16,072,480 | $16,615,799 | +$543,319 |
| Operating profit | $2,832,816 | $2,682,120 | -$150,696 |
| Operating margin | 17.63% | 16.14% | -1.48 percentage points |

Margin is total operating profit divided by total sales. The change uses unrounded ratios.

![Annual dashboard](10_Dashboard_Screenshots/Overview.png)

## Where the extra sales went

Higher volume added $285,640 at budgeted unit margins. Lower realized prices absorbed $163,631, higher fulfillment costs per unit absorbed $240,719 and overhead took another $31,986. These four effects explain the entire shortfall.

**Start with Q3.** It accounted for $111,676 of the annual miss (74.1%). Its $123,224 unit cost overrun alone exceeded that quarter's profit gap. Compare freight invoices and shipment mix with the assumptions behind the budget before changing rates.

![Third quarter detail](10_Dashboard_Screenshots/Q3.png)

**Separate the regional decisions.** West fell $111,626 short, including $92,136 from lower volume. Check order counts and units per order there. East gained $261,370 from volume but gave up $190,090 on price. Review realized prices by customer and product. Central finished $12,751 ahead. Quarter and region are overlapping views of the same dollars.

## Explore the case

- Download [Dashboard.html](Dashboard.html) and open it locally. Choose Q3, then switch between West and East to compare drivers.
- Extract the whole project and open [Budget.pbip](07_Power_BI/Budget.pbip) in Power BI Desktop. Select **Refresh now** to load the embedded snapshot. Select a quarter twice to return to the annual view. The table shows exact amounts behind rounded cards.
- Inspect the [regional results](03_Results/region.csv), [quarterly results](03_Results/qtr.csv) and [SQL calculations](04_SQL/bridge.sql).

## Reproduce the analysis

From the project root in a Python environment, run the following commands. Close the Power BI project before rebuilding it. The first script regenerates the synthetic CSV files.

~~~sh
python -m pip install -r requirements.txt
python 05_Python/generate.py
python 05_Python/analyze.py
python 05_Python/powerbi.py
~~~

DuckDB aggregates four ledger entries per region and month before matching each budget row. This prevents a fourfold overstatement of the plan. The [Snowflake check](06_Snowflake/Check.sql) uses inline quarterly summaries and can run with an active warehouse.

See the [business brief](01_Business_Requirements/Brief.md) and [validation notes](09_Documentation/QA.md).
