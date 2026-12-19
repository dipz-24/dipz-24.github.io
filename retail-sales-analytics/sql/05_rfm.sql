-- 05 — RFM (as-of 2011-12-10, day after last transaction)
SELECT
  customer_id,
  MAX(invoice_date) AS last_purchase,
  DATE_DIFF('day', MAX(invoice_date), DATE '2011-12-10') AS recency_days,
  COUNT(DISTINCT invoice_no) AS frequency,
  SUM(revenue) AS monetary
FROM sales_clean
WHERE customer_id IS NOT NULL
GROUP BY customer_id;
-- Note: DuckDB uses DATE_DIFF. In SQLite use julianday('2011-12-10') - julianday(MAX(invoice_date)).
-- Then score R/F/M into quintiles in Python or Power BI and label: Champions, Loyal, At Risk, Lost.
