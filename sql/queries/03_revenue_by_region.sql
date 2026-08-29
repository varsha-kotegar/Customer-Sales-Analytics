-- =========================================================
-- Business Question 3: Which regions and countries generate the most revenue?
-- Analyzes lead counts, converted customers, conversion rates, total revenue, and AOV across regions
-- =========================================================

SELECT
    region,
    country,
    COUNT(lead_id) AS total_leads,
    SUM(conversion_status) AS converted_customers,
    ROUND(CAST(SUM(conversion_status) AS FLOAT) / COUNT(lead_id) * 100.0, 2) AS conversion_rate_pct,
    ROUND(SUM(actual_revenue), 2) AS total_revenue,
    ROUND(AVG(CASE WHEN actual_revenue > 0 THEN actual_revenue END), 2) AS avg_order_value
FROM leads
GROUP BY region, country
ORDER BY total_revenue DESC;
