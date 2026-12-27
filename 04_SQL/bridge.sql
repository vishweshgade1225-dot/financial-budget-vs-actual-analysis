-- Aggregate actual entries first to avoid repeating the monthly budget.
WITH ledger AS (
 SELECT period,region,sum(units) AS aq,sum(sales) AS revenue,
 sum(fulfillment) AS cost,sum(overhead) AS fixed
 FROM actual GROUP BY 1,2
)
SELECT b.period, b.region, 'Q'||ceil(b.period/3)::int AS qtr,
 b.units*b.price AS plan_sales, revenue AS actual_sales,
 b.units*(b.price-b.unit_cost)-b.overhead AS plan_profit,
 revenue-cost-fixed AS actual_profit,
 (aq-b.units)*(b.price-b.unit_cost) AS volume_effect,
 revenue-aq*b.price AS price_effect,
 aq*b.unit_cost-cost AS cost_effect,
 b.overhead-fixed AS overhead_effect
FROM budget b JOIN ledger USING(period,region)
ORDER BY 1,2;
