-- =========================================================
-- Business Question 5: Which sales representatives perform best?
-- Generates a Sales Rep Leaderboard with leads, qualified leads, conversions, win rate %, revenue, and deal size
-- =========================================================

SELECT
    sr.name AS sales_rep,
    sr.tier,
    sr.region,
    COUNT(l.lead_id) AS total_leads,
    SUM(CASE WHEN l.funnel_stage IN ('Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted') THEN 1 ELSE 0 END) AS qualified_leads,
    SUM(l.conversion_status) AS total_conversions,
    ROUND(CAST(SUM(l.conversion_status) AS FLOAT) / COUNT(l.lead_id) * 100.0, 2) AS conversion_rate_pct,
    ROUND(SUM(l.actual_revenue), 2) AS total_revenue_generated,
    ROUND(AVG(CASE WHEN l.actual_revenue > 0 THEN l.actual_revenue END), 2) AS avg_deal_value,
    DENSE_RANK() OVER (ORDER BY SUM(l.actual_revenue) DESC) AS revenue_rank
FROM sales_representatives sr
LEFT JOIN leads l ON sr.sales_rep_id = l.sales_rep_id
GROUP BY sr.sales_rep_id, sr.name, sr.tier, sr.region
ORDER BY revenue_rank;
