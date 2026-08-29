-- =========================================================
-- Business Question 8: Where are we losing customers in the sales funnel?
-- Calculates stage-by-stage counts, stage progression rates, and stage drop-off %
-- =========================================================

WITH funnel_counts AS (
    SELECT
        COUNT(lead_id) AS total_leads,
        SUM(CASE WHEN funnel_stage IN ('Contacted', 'Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted') THEN 1 ELSE 0 END) AS contacted,
        SUM(CASE WHEN funnel_stage IN ('Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted') THEN 1 ELSE 0 END) AS qualified,
        SUM(CASE WHEN funnel_stage IN ('Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted') THEN 1 ELSE 0 END) AS demo_booked,
        SUM(CASE WHEN funnel_stage IN ('Demo Completed', 'Follow-up', 'Negotiation', 'Converted') THEN 1 ELSE 0 END) AS demo_completed,
        SUM(CASE WHEN funnel_stage IN ('Follow-up', 'Negotiation', 'Converted') THEN 1 ELSE 0 END) AS follow_up,
        SUM(CASE WHEN funnel_stage IN ('Negotiation', 'Converted') THEN 1 ELSE 0 END) AS negotiation,
        SUM(CASE WHEN funnel_stage = 'Converted' THEN 1 ELSE 0 END) AS converted
    FROM leads
)
SELECT '1. Lead Generated' AS stage, total_leads AS leads_at_stage, 100.0 AS stage_conversion_pct, 0.0 AS dropoff_pct FROM funnel_counts
UNION ALL
SELECT '2. Contacted', contacted, ROUND(CAST(contacted AS FLOAT) / total_leads * 100.0, 2), ROUND((1 - CAST(contacted AS FLOAT) / total_leads) * 100.0, 2) FROM funnel_counts
UNION ALL
SELECT '3. Qualified', qualified, ROUND(CAST(qualified AS FLOAT) / contacted * 100.0, 2), ROUND((1 - CAST(qualified AS FLOAT) / contacted) * 100.0, 2) FROM funnel_counts
UNION ALL
SELECT '4. Demo Booked', demo_booked, ROUND(CAST(demo_booked AS FLOAT) / qualified * 100.0, 2), ROUND((1 - CAST(demo_booked AS FLOAT) / qualified) * 100.0, 2) FROM funnel_counts
UNION ALL
SELECT '5. Demo Completed', demo_completed, ROUND(CAST(demo_completed AS FLOAT) / demo_booked * 100.0, 2), ROUND((1 - CAST(demo_completed AS FLOAT) / demo_booked) * 100.0, 2) FROM funnel_counts
UNION ALL
SELECT '6. Follow-up', follow_up, ROUND(CAST(follow_up AS FLOAT) / demo_completed * 100.0, 2), ROUND((1 - CAST(follow_up AS FLOAT) / demo_completed) * 100.0, 2) FROM funnel_counts
UNION ALL
SELECT '7. Negotiation', negotiation, ROUND(CAST(negotiation AS FLOAT) / follow_up * 100.0, 2), ROUND((1 - CAST(negotiation AS FLOAT) / follow_up) * 100.0, 2) FROM funnel_counts
UNION ALL
SELECT '8. Converted', converted, ROUND(CAST(converted AS FLOAT) / negotiation * 100.0, 2), ROUND((1 - CAST(converted AS FLOAT) / negotiation) * 100.0, 2) FROM funnel_counts;
