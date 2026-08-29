"""
Core Analytics & Statistical Calculations Engine
Provides modular computation functions for KPIs, Funnel, Segments, Cohorts, and Statistical Correlations.
"""

import numpy as np
import pandas as pd
from scipy import stats

def format_compact_currency(value):
    """Formats numeric currency into compact strings like $4.25M or $125.4K."""
    if value is None or pd.isna(value):
        return "$0"
    val = float(value)
    abs_val = abs(val)
    sign = "-" if val < 0 else ""
    if abs_val >= 1_000_000:
        return f"{sign}${abs_val / 1_000_000:.2f}M"
    elif abs_val >= 1_000:
        return f"{sign}${abs_val / 1_000:.1f}K"
    else:
        return f"{sign}${abs_val:.2f}"

def format_compact_number(value):
    """Formats raw numbers into compact strings like 15.0K or 2.69K."""
    if value is None or pd.isna(value):
        return "0"
    val = float(value)
    abs_val = abs(val)
    sign = "-" if val < 0 else ""
    if abs_val >= 1_000_000:
        return f"{sign}{abs_val / 1_000_000:.2f}M"
    elif abs_val >= 1_000:
        return f"{sign}{abs_val / 1_000:.1f}K"
    else:
        return f"{sign}{int(val):,}"

def format_percentage(value, decimals=1):
    """Formats percentage values cleanly."""
    if value is None or pd.isna(value):
        return "0.0%"
    return f"{float(value):.{decimals}f}%"

def filter_datasets(df_leads, df_customers, df_tx, filters=None):
    """Filters dataframes based on user selected side-bar filters."""
    if not filters:
        return df_leads, df_customers, df_tx

    fl_leads = df_leads.copy()
    fl_cust = df_customers.copy()
    fl_tx = df_tx.copy()

    # Convert date columns
    fl_leads['lead_date'] = pd.to_datetime(fl_leads['lead_date'])
    if 'signup_date' in fl_cust.columns:
        fl_cust['signup_date'] = pd.to_datetime(fl_cust['signup_date'])
    if 'transaction_date' in fl_tx.columns:
        fl_tx['transaction_date'] = pd.to_datetime(fl_tx['transaction_date'])

    # Date range filter
    if filters.get("date_range"):
        start_d, end_d = filters["date_range"]
        fl_leads = fl_leads[(fl_leads['lead_date'] >= pd.to_datetime(start_d)) & (fl_leads['lead_date'] <= pd.to_datetime(end_d))]
        if 'signup_date' in fl_cust.columns:
            fl_cust = fl_cust[(fl_cust['signup_date'] >= pd.to_datetime(start_d)) & (fl_cust['signup_date'] <= pd.to_datetime(end_d))]
        if 'transaction_date' in fl_tx.columns:
            fl_tx = fl_tx[(fl_tx['transaction_date'] >= pd.to_datetime(start_d)) & (fl_tx['transaction_date'] <= pd.to_datetime(end_d))]

    # Categorical filters
    if filters.get("country") and filters["country"] != "All":
        fl_leads = fl_leads[fl_leads['country'] == filters["country"]]
        fl_cust = fl_cust[fl_cust['country'] == filters["country"]]
        fl_tx = fl_tx[fl_tx['country'] == filters["country"]]

    if filters.get("region") and filters["region"] != "All":
        fl_leads = fl_leads[fl_leads['region'] == filters["region"]]
        fl_cust = fl_cust[fl_cust['region'] == filters["region"]]
        fl_tx = fl_tx[fl_tx['region'] == filters["region"]]

    if filters.get("lead_source") and filters["lead_source"] != "All":
        fl_leads = fl_leads[fl_leads['lead_source'] == filters["lead_source"]]
        fl_cust = fl_cust[fl_cust['acquisition_source'] == filters["lead_source"]]

    if filters.get("course") and filters["course"] != "All":
        fl_leads = fl_leads[fl_leads['course_interest_id'] == filters["course"]]
        fl_cust = fl_cust[fl_cust['first_course_id'] == filters["course"]]
        fl_tx = fl_tx[fl_tx['course_id'] == filters["course"]]

    if filters.get("customer_segment") and filters["customer_segment"] != "All":
        fl_leads = fl_leads[fl_leads['customer_segment'] == filters["customer_segment"]]
        fl_cust = fl_cust[fl_cust['customer_segment'] == filters["customer_segment"]]

    if filters.get("sales_rep") and filters["sales_rep"] != "All":
        fl_leads = fl_leads[fl_leads['sales_rep_id'] == filters["sales_rep"]]
        fl_cust = fl_cust[fl_cust['sales_rep_id'] == filters["sales_rep"]]
        fl_tx = fl_tx[fl_tx['sales_rep_id'] == filters["sales_rep"]]

    return fl_leads, fl_cust, fl_tx


def calculate_executive_kpis(df_leads, df_customers, df_tx):
    """Calculates top-level KPI card metrics with prior period comparisons."""
    total_leads = len(df_leads)
    total_customers = len(df_customers)
    total_conversions = df_leads['conversion_status'].sum() if total_leads > 0 else 0
    
    conversion_rate = (total_conversions / total_leads * 100) if total_leads > 0 else 0.0
    total_revenue = df_tx['amount'].sum() if len(df_tx) > 0 else 0.0
    avg_order_value = df_tx['amount'].mean() if len(df_tx) > 0 else 0.0
    avg_ltv = df_customers['lifetime_value'].mean() if len(df_customers) > 0 else 0.0

    # Retention rate (% Active or Growth/High Value)
    active_cust = len(df_customers[df_customers['retention_status'] == 'Active']) if len(df_customers) > 0 else 0
    retention_rate = (active_cust / total_customers * 100) if total_customers > 0 else 0.0

    # Prior Period Comparison logic (splitting dataset in half by date if present)
    revenue_delta_pct = None
    leads_delta_pct = None
    conv_delta_pp = None

    if total_leads > 0 and 'lead_date' in df_leads.columns:
        leads_sorted = df_leads.sort_values('lead_date')
        min_date = pd.to_datetime(leads_sorted['lead_date']).min()
        max_date = pd.to_datetime(leads_sorted['lead_date']).max()
        mid_date = min_date + (max_date - min_date) / 2

        curr_leads = df_leads[pd.to_datetime(df_leads['lead_date']) >= mid_date]
        prev_leads = df_leads[pd.to_datetime(df_leads['lead_date']) < mid_date]

        if len(prev_leads) > 0 and len(curr_leads) > 0:
            leads_delta_pct = ((len(curr_leads) - len(prev_leads)) / len(prev_leads)) * 100
            curr_conv = (curr_leads['conversion_status'].sum() / len(curr_leads)) * 100
            prev_conv = (prev_leads['conversion_status'].sum() / len(prev_leads)) * 100
            conv_delta_pp = curr_conv - prev_conv

    if len(df_tx) > 0 and 'transaction_date' in df_tx.columns:
        tx_sorted = df_tx.sort_values('transaction_date')
        min_tx_date = pd.to_datetime(tx_sorted['transaction_date']).min()
        max_tx_date = pd.to_datetime(tx_sorted['transaction_date']).max()
        mid_tx_date = min_tx_date + (max_tx_date - min_tx_date) / 2

        curr_tx_rev = df_tx[pd.to_datetime(df_tx['transaction_date']) >= mid_tx_date]['amount'].sum()
        prev_tx_rev = df_tx[pd.to_datetime(df_tx['transaction_date']) < mid_tx_date]['amount'].sum()

        if prev_tx_rev > 0:
            revenue_delta_pct = ((curr_tx_rev - prev_tx_rev) / prev_tx_rev) * 100

    return {
        "total_leads": total_leads,
        "total_customers": total_customers,
        "conversion_rate": round(conversion_rate, 2),
        "total_revenue": round(total_revenue, 2),
        "avg_order_value": round(avg_order_value, 2),
        "avg_ltv": round(avg_ltv, 2),
        "retention_rate": round(retention_rate, 2),
        "revenue_delta_pct": round(revenue_delta_pct, 1) if revenue_delta_pct is not None else None,
        "leads_delta_pct": round(leads_delta_pct, 1) if leads_delta_pct is not None else None,
        "conv_delta_pp": round(conv_delta_pp, 1) if conv_delta_pp is not None else None
    }


def calculate_funnel_metrics(df_leads):
    """Calculates funnel progression counts and stage-wise drop-off rates."""
    stages = [
        ("Lead Generated", len(df_leads)),
        ("Contacted", len(df_leads[df_leads['funnel_stage'].isin(['Contacted', 'Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted'])])),
        ("Qualified", len(df_leads[df_leads['funnel_stage'].isin(['Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted'])])),
        ("Demo Booked", len(df_leads[df_leads['funnel_stage'].isin(['Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted'])])),
        ("Demo Completed", len(df_leads[df_leads['funnel_stage'].isin(['Demo Completed', 'Follow-up', 'Negotiation', 'Converted'])])),
        ("Follow-up", len(df_leads[df_leads['funnel_stage'].isin(['Follow-up', 'Negotiation', 'Converted'])])),
        ("Negotiation", len(df_leads[df_leads['funnel_stage'].isin(['Negotiation', 'Converted'])])),
        ("Converted", len(df_leads[df_leads['funnel_stage'] == 'Converted']))
    ]

    funnel_df = pd.DataFrame(stages, columns=['Stage', 'Count'])
    
    # Calculate conversion from previous stage & drop-off %
    funnel_df['Conversion_From_Prev_%'] = 100.0
    funnel_df['Dropoff_%'] = 0.0

    for i in range(1, len(funnel_df)):
        prev_count = funnel_df.loc[i - 1, 'Count']
        curr_count = funnel_df.loc[i, 'Count']
        if prev_count > 0:
            funnel_df.loc[i, 'Conversion_From_Prev_%'] = round((curr_count / prev_count) * 100, 2)
            funnel_df.loc[i, 'Dropoff_%'] = round((1 - curr_count / prev_count) * 100, 2)

    return funnel_df


def calculate_sales_rep_leaderboard(df_leads, df_reps):
    """Generates sales representative performance metrics table."""
    rep_summary = df_leads.groupby('sales_rep_id').agg(
        total_leads=('lead_id', 'count'),
        qualified_leads=('funnel_stage', lambda s: s.isin(['Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted']).sum()),
        conversions=('conversion_status', 'sum'),
        total_revenue=('actual_revenue', 'sum')
    ).reset_index()

    rep_summary = rep_summary.merge(df_reps[['sales_rep_id', 'name', 'tier', 'region']], on='sales_rep_id', how='left')
    rep_summary['conversion_rate_%'] = round((rep_summary['conversions'] / rep_summary['total_leads']) * 100, 2)
    rep_summary['avg_deal_value'] = round(rep_summary['total_revenue'] / rep_summary['conversions'].replace(0, np.nan), 2).fillna(0)
    
    rep_summary = rep_summary.sort_values(by='total_revenue', ascending=False)
    rep_summary['rank'] = range(1, len(rep_summary) + 1)

    return rep_summary[['rank', 'name', 'tier', 'region', 'total_leads', 'qualified_leads', 'conversions', 'conversion_rate_%', 'total_revenue', 'avg_deal_value']]


def calculate_cohort_matrix(df_customers, df_tx):
    """Calculates month-over-month cohort retention matrix."""
    if len(df_customers) == 0 or len(df_tx) == 0:
        return pd.DataFrame()

    cust_df = df_customers.copy()
    cust_df['signup_month'] = pd.to_datetime(cust_df['signup_date']).dt.to_period('M')

    tx_df = df_tx.copy()
    tx_df['tx_month'] = pd.to_datetime(tx_df['transaction_date']).dt.to_period('M')

    merged = tx_df.merge(cust_df[['customer_id', 'signup_month']], on='customer_id')
    merged['cohort_period'] = (merged['tx_month'] - merged['signup_month']).apply(lambda x: x.n)

    cohort_data = merged.groupby(['signup_month', 'cohort_period'])['customer_id'].nunique().reset_index()

    # Pivot cohort matrix
    cohort_matrix = cohort_data.pivot(index='signup_month', columns='cohort_period', values='customer_id')
    
    # Calculate percentages
    cohort_sizes = cust_df.groupby('signup_month')['customer_id'].nunique()
    retention_matrix = cohort_matrix.divide(cohort_sizes, axis=0) * 100

    return retention_matrix.round(1)


def calculate_statistical_summary(df_leads, df_tx, df_cust):
    """Computes statistical summaries (mean, median, std, percentiles, correlation)."""
    rev_series = df_tx['amount'] if len(df_tx) > 0 else pd.Series([0])
    ltv_series = df_cust['lifetime_value'] if len(df_cust) > 0 else pd.Series([0])
    followup_series = df_leads['follow_up_count'] if len(df_leads) > 0 else pd.Series([0])

    stats_dict = {
        "revenue_mean": round(rev_series.mean(), 2),
        "revenue_median": round(rev_series.median(), 2),
        "revenue_std": round(rev_series.std(), 2),
        "revenue_p25": round(rev_series.quantile(0.25), 2),
        "revenue_p75": round(rev_series.quantile(0.75), 2),
        "revenue_p90": round(rev_series.quantile(0.90), 2),
        
        "ltv_mean": round(ltv_series.mean(), 2),
        "ltv_median": round(ltv_series.median(), 2),
        "ltv_std": round(ltv_series.std(), 2),
        "ltv_p25": round(ltv_series.quantile(0.25), 2),
        "ltv_p75": round(ltv_series.quantile(0.75), 2),
        
        # Follow-up vs Conversion correlation
        "corr_followup_conversion": round(df_leads['follow_up_count'].corr(df_leads['conversion_status']), 3) if len(df_leads) > 0 else 0.0,
        # Discount vs Revenue correlation in transactions
        "corr_discount_revenue": round(df_tx['discount_pct'].corr(df_tx['amount']), 3) if len(df_tx) > 0 else 0.0,
    }

    return stats_dict
