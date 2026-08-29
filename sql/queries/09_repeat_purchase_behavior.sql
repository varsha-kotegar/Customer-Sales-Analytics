-- =========================================================
-- Business Question 9: How do repeat customers differ in LTV and value from 1-time buyers?
-- Compares single-purchase vs repeat customers across total count, revenue contribution, and average LTV
-- =========================================================

SELECT
    CASE WHEN total_orders = 1 THEN '1-Time Buyer' ELSE 'Repeat Buyer (2+ Orders)' END AS customer_type,
    COUNT(customer_id) AS total_customers,
    ROUND(SUM(lifetime_value), 2) AS total_revenue,
    ROUND(AVG(lifetime_value), 2) AS avg_customer_ltv,
    ROUND(AVG(total_orders), 2) AS avg_order_count,
    ROUND(SUM(lifetime_value) / (SELECT SUM(lifetime_value) FROM customers) * 100.0, 2) AS revenue_share_pct
FROM customers
GROUP BY 1
ORDER BY total_revenue DESC;
