-- Exclude the partial final month.
WITH monthly AS (
 SELECT year_month, sum(revenue) sales FROM sales_clean
 WHERE year_month < '2011-12' GROUP BY year_month
), paired AS (
 SELECT *, lag(sales) OVER (ORDER BY year_month) prior_sales FROM monthly
)
SELECT year_month, round(sales,2) gross_gbp,
 round(100*(sales/nullif(prior_sales,0)-1),2) growth_pct
FROM paired ORDER BY year_month;
