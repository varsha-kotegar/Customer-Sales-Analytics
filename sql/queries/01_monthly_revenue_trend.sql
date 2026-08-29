-- =========================================================
-- Business Question 1: What is our monthly sales trend?
-- Calculates total monthly revenue, transaction count, AOV, and MoM Growth %
-- =========================================================

WITH monthly_sales AS (
    SELECT
        STRFTIME('%Y-%m', transaction_date) AS sales_month,
        COUNT(transaction_id) AS total_transactions,
        COUNT(DISTINCT customer_id) AS unique_buyers,
        SUM(amount) AS total_revenue,
        ROUND(AVG(amount), 2) AS avg_order_value
    FROM transactions
    WHERE payment_status = 'Completed'
    GROUP BY 1
)
SELECT
    sales_month,
    total_transactions,
    unique_buyers,
    ROUND(total_revenue, 2) AS total_revenue,
    avg_order_value,
    ROUND(
        (total_revenue - LAG(total_revenue, 1) OVER (ORDER BY sales_month)) 
        / LAG(total_revenue, 1) OVER (ORDER BY sales_month) * 100.0, 
        2
    ) AS mom_revenue_growth_pct
FROM monthly_sales
ORDER BY sales_month;
