-- 01 — KPIs (use sales_clean for revenue, or sales_all with filters)
SELECT
  COUNT(DISTINCT invoice_no) AS invoices,
  COUNT(DISTINCT customer_id) AS customers,
  SUM(revenue) AS total_revenue,
  SUM(revenue) / COUNT(DISTINCT invoice_no) AS avg_order_value
FROM sales_clean;
