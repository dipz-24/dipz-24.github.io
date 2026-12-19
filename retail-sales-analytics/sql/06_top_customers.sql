-- Anonymous ranking by gross spend. Break ties by ID without exporting it.
WITH buyers AS (
 SELECT customer_id, count(DISTINCT invoice_no) orders, sum(revenue) spend
 FROM sales_clean WHERE customer_id IS NOT NULL GROUP BY customer_id
)
SELECT row_number() OVER (ORDER BY spend DESC, customer_id) AS position,
 orders, round(spend,2) AS gross_gbp
FROM buyers ORDER BY position LIMIT 10;
