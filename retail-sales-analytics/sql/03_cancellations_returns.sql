-- 03 — Cancellation / return loss (use sales_all with flags)
SELECT
  SUM(CASE WHEN is_cancellation = 1 THEN revenue ELSE 0 END) AS cancelled_revenue,
  SUM(CASE WHEN is_return = 1 THEN revenue ELSE 0 END) AS return_revenue,
  SUM(CASE WHEN is_cancellation = 1 THEN 1 ELSE 0 END) AS cancelled_rows
FROM sales_all;
