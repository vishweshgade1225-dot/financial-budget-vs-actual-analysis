WITH quarterly(q,ps,acs,pp,ap,vol,pricing,unit_costs,overheads) AS (SELECT * FROM VALUES
('Q1', 3540080, 3662400, 509736, 494942, 67927, -45240, -33170, -4311),
('Q2', 3876000, 4000512, 649200, 633988, 67007, -42248, -38042, -1929),
('Q3', 3953520, 4080803, 681384, 569708, 64016, -32397, -123224, -20071),
('Q4', 4702880, 4872084, 992496, 983482, 86690, -43746, -46283, -5675)
)
SELECT COALESCE(q,'Year') AS period_name,SUM(ps) AS plan_sales,SUM(acs) AS sales,
SUM(pp) AS plan_profit,SUM(ap) AS profit,SUM(ap-pp) AS gap,
SUM(ABS(ap-pp-vol-pricing-unit_costs-overheads)) AS residual
FROM quarterly GROUP BY ROLLUP(q) ORDER BY 1;