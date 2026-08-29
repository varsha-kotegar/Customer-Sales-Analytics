"""
Page 2 — Sales Performance Dashboard
"""

import sys
import os
import streamlit as st
import pandas as pd
import plotly.express as px

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.database.db_manager import db
from dashboard.components.ui import inject_custom_css, render_corporate_kpi_card, get_global_sidebar_filters
from src.analytics.metrics import (
    filter_datasets, 
    calculate_funnel_metrics, 
    calculate_sales_rep_leaderboard,
    format_compact_currency,
    format_compact_number,
    format_percentage
)

st.set_page_config(page_title="Sales Performance | SkillGlobe", layout="wide")
inject_custom_css()

# Load Data
df_leads = db.run_query("SELECT * FROM leads;")
df_customers = db.run_query("SELECT * FROM customers;")
df_products = db.run_query("SELECT * FROM products;")
df_reps = db.run_query("SELECT * FROM sales_representatives;")
df_tx = db.run_query("SELECT * FROM transactions;")

# Filters
filters = get_global_sidebar_filters(df_leads, df_products, df_reps)
fl_leads, fl_cust, fl_tx = filter_datasets(df_leads, df_customers, df_tx, filters)

start_d, end_d = filters["date_range"]

# Header
st.title("Sales Performance")
st.caption(f"International Education Business | Lead Conversion & Sales Force Productivity | {start_d} to {end_d}")
st.markdown("---")

# Dynamic Funnel Drop-off Analysis Calculation
df_funnel = calculate_funnel_metrics(fl_leads)
if len(df_funnel) >= 2:
    # Exclude initial row (dropoff 0)
    drop_df = df_funnel.iloc[1:].sort_values(by='Dropoff_%', ascending=False)
    worst_stage_row = drop_df.iloc[0]
    prev_stage_name = df_funnel.iloc[drop_df.index[0] - 1]['Stage']
    curr_stage_name = worst_stage_row['Stage']
    largest_dropoff_str = f"Largest Drop-off: {prev_stage_name} → {curr_stage_name} ({worst_stage_row['Dropoff_%']:.1f}% loss)"
else:
    largest_dropoff_str = "Largest Drop-off: N/A"

# Top Metrics
c1, c2, c3, c4 = st.columns(4)
with c1:
    qual_leads = len(fl_leads[fl_leads['funnel_stage'].isin(['Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted'])])
    render_corporate_kpi_card("Qualified Leads", format_compact_number(qual_leads), neutral_subtext="Sales Qualified")
with c2:
    demo_attended_pct = (len(fl_leads[fl_leads['demo_attended']==1]) / max(1, len(fl_leads[fl_leads['demo_booked']==1])) * 100)
    render_corporate_kpi_card("Demo Attendance Rate", format_percentage(demo_attended_pct), neutral_subtext="Completed Consultations")
with c3:
    conversions = fl_leads['conversion_status'].sum()
    render_corporate_kpi_card("Total Conversions", format_compact_number(conversions), neutral_subtext="Closed Won Deals")
with c4:
    avg_deal = fl_leads['actual_revenue'].sum() / max(1, conversions)
    render_corporate_kpi_card("Average Deal Value", format_compact_currency(avg_deal), neutral_subtext="Per Converted Customer")

st.markdown(f"**Funnel Pipeline Insight**: `{largest_dropoff_str}`")
st.markdown("---")

# Section 1: Sales Funnel Breakdown
st.markdown("<div class='corporate-header'>Sales funnel drop-off analysis</div>", unsafe_allow_html=True)
col_f1, col_f2 = st.columns([1.2, 1])

with col_f1:
    fig_fun = px.funnel(df_funnel, x='Count', y='Stage',
                        color_discrete_sequence=px.colors.sequential.Blues_r)
    fig_fun.update_layout(template="plotly_white", height=360, showlegend=False, margin=dict(l=20, r=20, t=20, b=20))
    st.plotly_chart(fig_fun, use_container_width=True)

with col_f2:
    st.dataframe(
        df_funnel.style.format({
            "Count": "{:,}",
            "Conversion_From_Prev_%": "{:.1f}%",
            "Dropoff_%": "{:.1f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

st.markdown("---")

# Section 2: Sales Representative Leaderboard Table (Sortable)
st.markdown("<div class='corporate-header'>Sales representative performance</div>", unsafe_allow_html=True)

rep_df = calculate_sales_rep_leaderboard(fl_leads, df_reps)

st.dataframe(
    rep_df.style.format({
        "total_leads": "{:,}",
        "qualified_leads": "{:,}",
        "conversions": "{:,}",
        "conversion_rate_%": "{:.1f}%",
        "total_revenue": "${:,.2f}",
        "avg_deal_value": "${:,.2f}"
    }),
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

# Section 3: Revenue & Conversion by Representative & Source
c_rep1, c_rep2 = st.columns(2)

with c_rep1:
    st.markdown("<div class='corporate-header'>Which representatives generate top revenue?</div>", unsafe_allow_html=True)
    fig_rep_rev = px.bar(rep_df.head(10), x='name', y='total_revenue', color='tier',
                         labels={'name': 'Sales Representative', 'total_revenue': 'Revenue ($)', 'tier': 'Tier'},
                         color_discrete_map={'Top': '#1E40AF', 'Mid': '#2563EB', 'Junior': '#94A3B8'})
    fig_rep_rev.update_layout(template="plotly_white", height=320, margin=dict(l=20, r=20, t=20, b=20))
    st.plotly_chart(fig_rep_rev, use_container_width=True)

with c_rep2:
    st.markdown("<div class='corporate-header'>Which channels convert best?</div>", unsafe_allow_html=True)
    src_stats = fl_leads.groupby('lead_source').agg(
        total=('lead_id', 'count'),
        converted=('conversion_status', 'sum'),
        revenue=('actual_revenue', 'sum')
    ).reset_index()
    src_stats['conv_rate'] = (src_stats['converted'] / src_stats['total']) * 100
    src_stats = src_stats.sort_values(by='conv_rate', ascending=True)

    fig_src_conv = px.bar(src_stats, y='lead_source', x='conv_rate', orientation='h', text_auto='.1f',
                          color_discrete_sequence=['#0F172A'],
                          labels={'conv_rate': 'Conversion Rate (%)', 'lead_source': 'Lead Channel'})
    fig_src_conv.update_layout(template="plotly_white", height=320, margin=dict(l=20, r=20, t=20, b=20))
    st.plotly_chart(fig_src_conv, use_container_width=True)
