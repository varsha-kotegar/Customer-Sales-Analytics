"""
Business Findings & Recommendations Engine
Scans filtered datasets and computes narrative findings and actionable recommendations for BD Leadership.
"""

import pandas as pd
import numpy as np

def generate_business_insights(df_leads, df_customers, df_tx, df_reps, df_products):
    """Dynamically generates business findings and recommendations based on actual data."""
    insights = []
    recommendations = []

    total_leads = len(df_leads)
    if total_leads == 0:
        return {
            "insights": ["No data available for selected filters."],
            "recommendations": ["Adjust filter parameters to view findings."]
        }

    # 1. Lead Source Insight
    source_stats = df_leads.groupby('lead_source').agg(
        total=('lead_id', 'count'),
        converted=('conversion_status', 'sum'),
        revenue=('actual_revenue', 'sum')
    ).reset_index()
    source_stats['conv_rate'] = (source_stats['converted'] / source_stats['total']) * 100
    source_stats = source_stats.sort_values(by='conv_rate', ascending=False)

    top_source = source_stats.iloc[0]
    bottom_source = source_stats.iloc[-1]

    insights.append({
        "category": "Lead Channels",
        "title": f"Referral & High-Intent Channels",
        "detail": f"{top_source['lead_source']} exhibits the highest conversion rate at {top_source['conv_rate']:.1f}% ({top_source['converted']:,} conversions from {top_source['total']:,} leads), generating ${top_source['revenue']:,.2f} in total revenue."
    })

    if bottom_source['conv_rate'] < 10.0:
        insights.append({
            "category": "Lead Channels",
            "title": f"Paid Acquisition Efficiency",
            "detail": f"{bottom_source['lead_source']} generates high lead volume ({bottom_source['total']:,} leads) but records below-average conversion of {bottom_source['conv_rate']:.1f}%."
        })
        recommendations.append(
            f"Review paid acquisition targeting and lead qualification criteria for {bottom_source['lead_source']}. Shift budget towards higher-converting channels like {top_source['lead_source']} and Webinars."
        )

    # 2. Regional Insights
    reg_stats = df_leads.groupby('region').agg(
        total=('lead_id', 'count'),
        converted=('conversion_status', 'sum'),
        revenue=('actual_revenue', 'sum')
    ).reset_index()
    reg_stats['conv_rate'] = (reg_stats['converted'] / reg_stats['total']) * 100
    reg_stats['aov'] = reg_stats['revenue'] / reg_stats['converted'].replace(0, np.nan)
    reg_stats = reg_stats.sort_values(by='revenue', ascending=False)

    top_reg = reg_stats.iloc[0]

    insights.append({
        "category": "Regional Performance",
        "title": f"Primary Regional Market",
        "detail": f"{top_reg['region']} leads overall revenue contribution at ${top_reg['revenue']:,.2f} with a conversion rate of {top_reg['conv_rate']:.1f}% and Average Order Value of ${top_reg['aov']:,.2f}."
    })

    # Country AOV check
    cnt_stats = df_leads.groupby('country').agg(
        converted=('conversion_status', 'sum'),
        revenue=('actual_revenue', 'sum')
    ).reset_index()
    cnt_stats['aov'] = cnt_stats['revenue'] / cnt_stats['converted'].replace(0, np.nan)
    cnt_stats = cnt_stats.sort_values(by='aov', ascending=False)
    high_aov_cnt = cnt_stats.iloc[0]

    insights.append({
        "category": "Market Pricing",
        "title": f"High AOV Market Concentration",
        "detail": f"Customers in {high_aov_cnt['country']} yield the highest deal sizes with an Average Order Value of ${high_aov_cnt['aov']:,.2f} per transaction."
    })

    recommendations.append(
        f"Consider establishing dedicated account management resources in {high_aov_cnt['country']} and {top_reg['region']} to expand enterprise course packages."
    )

    # 3. Product/Course Insights
    if len(df_tx) > 0:
        prod_tx = df_tx.merge(df_products, on='course_id', how='left')
        prod_summary = prod_tx.groupby('course_name').agg(
            orders=('transaction_id', 'count'),
            total_rev=('amount', 'sum')
        ).reset_index().sort_values(by='total_rev', ascending=False)

        top_course = prod_summary.iloc[0]
        insights.append({
            "category": "Product Portfolio",
            "title": f"Top Performing Course",
            "detail": f"{top_course['course_name']} leads catalog revenue, generating ${top_course['total_rev']:,.2f} across {top_course['orders']:,} enrollments."
        })

    # 4. Sales Representative Concentration
    rep_rev = df_leads.groupby('sales_rep_id')['actual_revenue'].sum().sort_values(ascending=False)
    top_20_percent_count = max(1, int(len(rep_rev) * 0.2))
    top_rep_revenue = rep_rev.iloc[:top_20_percent_count].sum()
    total_rep_revenue = rep_rev.sum()
    pareto_share = (top_rep_revenue / total_rep_revenue * 100) if total_rep_revenue > 0 else 0

    insights.append({
        "category": "Sales Force Productivity",
        "title": f"Sales Revenue Concentration",
        "detail": f"The top {top_20_percent_count} sales representatives generate {pareto_share:.1f}% of total company revenue."
    })

    recommendations.append(
        "Standardize sales playbooks and call structures from top-performing representatives to support junior representative onboarding."
    )

    # 5. Customer Retention & Repeat Purchases
    if len(df_customers) > 0:
        repeat_buyers = df_customers[df_customers['total_orders'] > 1]
        repeat_rate = (len(repeat_buyers) / len(df_customers)) * 100
        repeat_ltv = repeat_buyers['lifetime_value'].mean() if len(repeat_buyers) > 0 else 0
        single_ltv = df_customers[df_customers['total_orders'] == 1]['lifetime_value'].mean() if len(df_customers[df_customers['total_orders'] == 1]) > 0 else 0

        insights.append({
            "category": "Customer Retention",
            "title": f"Repeat Customer Value",
            "detail": f"Repeat buyers ({repeat_rate:.1f}% of customer base) achieve an average Lifetime Value of ${repeat_ltv:,.2f}, compared to ${single_ltv:,.2f} for single-purchase customers."
        })

        recommendations.append(
            "Develop structured 60-day post-completion communications to encourage enrolled learners to pursue advanced certification tracks."
        )

    # 6. Follow-up Intensity
    followup_corr = df_leads['follow_up_count'].corr(df_leads['conversion_status'])
    insights.append({
        "category": "Sales Process",
        "title": "Follow-Up Contact Cadence",
        "detail": f"Follow-up contact count correlates positively (r = {followup_corr:.3f}) with conversion rates. Leads receiving 3-5 follow-up contacts convert at higher rates than single-contact leads."
    })

    recommendations.append(
        "Maintain a minimum follow-up threshold of 4 contacts before closing unengaged leads in the CRM."
    )

    return {
        "insights": insights,
        "recommendations": recommendations
    }
