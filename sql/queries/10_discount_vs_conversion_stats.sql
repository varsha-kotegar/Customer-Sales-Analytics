-- =========================================================
-- Business Question 10: How does discount percentage impact order value and conversion economics?
-- Evaluates transaction counts, total amount, average amount, and discount volume by discount tier
-- =========================================================

SELECT
    CASE 
        WHEN discount_pct = 0.0 THEN '0% (No Discount)'
        WHEN discount_pct <= 0.05 THEN '1% - 5% Low Discount'
        WHEN discount_pct <= 0.10 THEN '6% - 10% Moderate'
        WHEN discount_pct <= 0.15 THEN '11% - 15% High'
        ELSE '16%+ Aggressive'
    END AS discount_bracket,
    COUNT(transaction_id) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_revenue,
    ROUND(AVG(amount), 2) AS avg_transaction_amount,
    ROUND(AVG(discount_pct) * 100.0, 2) AS avg_discount_given_pct
FROM transactions
WHERE payment_status = 'Completed'
GROUP BY 1
ORDER BY avg_discount_given_pct ASC;
