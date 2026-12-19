-- 02 — Revenue by country (top 10)
SELECT country, SUM(revenue) AS revenue, COUNT(DISTINCT invoice_no) AS invoices
FROM sales_clean
GROUP BY country
ORDER BY revenue DESC
LIMIT 10;
