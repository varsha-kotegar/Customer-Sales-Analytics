-- =========================================================
-- Business Question 6: Which customer segments are most valuable?
-- Analyzes customer segmentation counts, average lifetime value, repeat order rates, and revenue share
-- =========================================================

SELECT
    customer_segment,
    COUNT(customer_id) AS total_customers,
    ROUND(SUM(lifetime_value), 2) AS segment_total_revenue,
    ROUND(AVG(lifetime_value), 2) AS avg_customer_ltv,
    SUM(CASE WHEN total_orders > 1 THEN 1 ELSE 0 END) AS repeat_buyers,
    ROUND(CAST(SUM(CASE WHEN total_orders > 1 THEN 1 ELSE 0 END) AS FLOAT) / COUNT(customer_id) * 100.0, 2) AS repeat_purchase_rate_pct,
    ROUND(AVG(total_orders), 2) AS avg_orders_per_customer
FROM customers
GROUP BY customer_segment
ORDER BY segment_total_revenue DESC;
