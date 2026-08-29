-- =========================================================
-- Business Question 7: What is our customer retention rate over time?
-- Performs cohort retention tracking customers acquired in a month over subsequent periods
-- =========================================================

WITH cohort_size AS (
    SELECT
        STRFTIME('%Y-%m', signup_date) AS cohort_month,
        COUNT(customer_id) AS initial_customers
    FROM customers
    GROUP BY 1
),
customer_activity AS (
    SELECT
        c.customer_id,
        STRFTIME('%Y-%m', c.signup_date) AS cohort_month,
        STRFTIME('%Y-%m', t.transaction_date) AS activity_month,
        (CAST(STRFTIME('%Y', t.transaction_date) AS INT) - CAST(STRFTIME('%Y', c.signup_date) AS INT)) * 12 +
        (CAST(STRFTIME('%m', t.transaction_date) AS INT) - CAST(STRFTIME('%m', c.signup_date) AS INT)) AS period_number
    FROM customers c
    JOIN transactions t ON c.customer_id = t.customer_id
    WHERE t.payment_status = 'Completed'
)
SELECT
    ca.cohort_month,
    cs.initial_customers,
    ca.period_number,
    COUNT(DISTINCT ca.customer_id) AS active_customers,
    ROUND(CAST(COUNT(DISTINCT ca.customer_id) AS FLOAT) / cs.initial_customers * 100.0, 2) AS retention_rate_pct
FROM customer_activity ca
JOIN cohort_size cs ON ca.cohort_month = cs.cohort_month
GROUP BY ca.cohort_month, cs.initial_customers, ca.period_number
ORDER BY ca.cohort_month, ca.period_number;
