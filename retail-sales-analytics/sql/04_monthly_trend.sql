-- 04 — Monthly trend
SELECT year_month, SUM(revenue) AS revenue
FROM sales_clean
GROUP BY year_month
ORDER BY year_month;
