-- =========================================================
-- Business Question 4: Which courses/products perform best?
-- Evaluates course sales volume, total revenue, average order value, and revenue contribution %
-- =========================================================

WITH course_totals AS (
    SELECT SUM(amount) AS grand_total_revenue FROM transactions WHERE payment_status = 'Completed'
)
SELECT
    p.course_name,
    p.category,
    p.base_price,
    COUNT(t.transaction_id) AS total_orders,
    COUNT(DISTINCT t.customer_id) AS unique_buyers,
    ROUND(SUM(t.amount), 2) AS total_revenue,
    ROUND(AVG(t.amount), 2) AS avg_transaction_amount,
    ROUND(SUM(t.amount) / c.grand_total_revenue * 100.0, 2) AS revenue_contribution_pct
FROM transactions t
JOIN products p ON t.course_id = p.course_id
CROSS JOIN course_totals c
WHERE t.payment_status = 'Completed'
GROUP BY p.course_id, p.course_name, p.category, p.base_price, c.grand_total_revenue
ORDER BY total_revenue DESC;
