-- =========================================================
-- Business Question 2: Which lead sources convert best and generate top value?
-- Evaluates total leads, qualified leads, conversions, conversion rate %, and revenue per lead
-- =========================================================

SELECT
    lead_source,
    COUNT(lead_id) AS total_leads,
    SUM(CASE WHEN funnel_stage IN ('Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted') THEN 1 ELSE 0 END) AS qualified_leads,
    SUM(conversion_status) AS converted_leads,
    ROUND(CAST(SUM(conversion_status) AS FLOAT) / COUNT(lead_id) * 100.0, 2) AS conversion_rate_pct,
    ROUND(CAST(SUM(CASE WHEN funnel_stage IN ('Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted') THEN 1 ELSE 0 END) AS FLOAT) / COUNT(lead_id) * 100.0, 2) AS qualification_rate_pct,
    ROUND(SUM(actual_revenue), 2) AS total_revenue,
    ROUND(SUM(actual_revenue) / COUNT(lead_id), 2) AS revenue_per_lead
FROM leads
GROUP BY lead_source
ORDER BY conversion_rate_pct DESC;
