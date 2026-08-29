"""
Page 3 — Customer Analytics Dashboard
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
    format_compact_currency,
    format_compact_number,
    format_percentage
)

st.set_page_config(page_title="Customer Analytics | SkillGlobe", layout="wide")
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
st.title("Customer Analytics")
st.caption(f"International Education Business | Segmentation & Lifetime Value | {start_d} to {end_d}")
st.markdown("---")

# Metrics Summary Row
c1, c2, c3, c4 = st.columns(4)
with c1:
    cust_cnt = len(fl_cust)
    render_corporate_kpi_card("Total Customers", format_compact_number(cust_cnt), neutral_subtext="Acquired in Period")
with c2:
    avg_ltv = fl_cust['lifetime_value'].mean() if cust_cnt > 0 else 0.0
    render_corporate_kpi_card("Average Lifetime Value", format_compact_currency(avg_ltv), neutral_subtext="Revenue Per Customer")
with c3:
    repeat_pct = (len(fl_cust[fl_cust['total_orders'] > 1]) / max(1, cust_cnt) * 100)
    render_corporate_kpi_card("Repeat Purchase Rate", format_percentage(repeat_pct), neutral_subtext="2+ Course Purchases")
with c4:
    active_pct = (len(fl_cust[fl_cust['retention_status'] == 'Active']) / max(1, cust_cnt) * 100)
    render_corporate_kpi_card("Customer Active Rate", format_percentage(active_pct), neutral_subtext="Active within 90 Days")

st.markdown("---")

# Section 1: Segmentation Distribution & Revenue Contribution
c_seg1, c_seg2 = st.columns(2)

with c_seg1:
    st.markdown("<div class='corporate-header'>How are customers distributed across segments?</div>", unsafe_allow_html=True)
    if len(fl_cust) > 0:
        seg_counts = fl_cust['customer_segment'].value_counts().reset_index()
        seg_counts.columns = ['Segment', 'Count']
        fig_seg = px.pie(seg_counts, names='Segment', values='Count', hole=0.4,
                         color='Segment',
                         color_discrete_map={
                             'High Value': '#1E40AF',
                             'Growth': '#2563EB',
                             'New': '#3B82F6',
                             'At Risk': '#F59E0B',
                             'Low Engagement': '#94A3B8'
                         })
        fig_seg.update_layout(template="plotly_white", height=320, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_seg, use_container_width=True)

with c_seg2:
    st.markdown("<div class='corporate-header'>Revenue contribution by customer segment</div>", unsafe_allow_html=True)
    if len(fl_cust) > 0:
        seg_rev = fl_cust.groupby('customer_segment')['lifetime_value'].sum().reset_index()
        fig_srev = px.bar(seg_rev, x='customer_segment', y='lifetime_value', text_auto='$,.0f',
                          color='customer_segment',
                          color_discrete_map={
                              'High Value': '#1E40AF',
                              'Growth': '#2563EB',
                              'New': '#3B82F6',
                              'At Risk': '#F59E0B',
                              'Low Engagement': '#94A3B8'
                          })
        fig_srev.update_layout(template="plotly_white", height=320, showlegend=False, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_srev, use_container_width=True)

st.markdown("---")

# Section 2: Lifetime Value (LTV) Distribution & Retention Status
c_ltv1, c_ltv2 = st.columns(2)

with c_ltv1:
    st.markdown("<div class='corporate-header'>Customer lifetime value distribution</div>", unsafe_allow_html=True)
    if len(fl_cust) > 0:
        fig_hist = px.histogram(fl_cust, x='lifetime_value', nbins=25, color_discrete_sequence=['#2563EB'],
                                labels={'lifetime_value': 'Lifetime Value ($)'})
        fig_hist.update_layout(template="plotly_white", height=320, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_hist, use_container_width=True)

with c_ltv2:
    st.markdown("<div class='corporate-header'>Customer retention status</div>", unsafe_allow_html=True)
    if len(fl_cust) > 0:
        ret_counts = fl_cust['retention_status'].value_counts().reset_index()
        ret_counts.columns = ['Status', 'Count']
        fig_ret = px.bar(ret_counts, x='Status', y='Count', text_auto=True,
                         color='Status',
                         color_discrete_map={'Active': '#16A34A', 'At Risk': '#F59E0B', 'Churned': '#DC2626'})
        fig_ret.update_layout(template="plotly_white", height=320, showlegend=False, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_ret, use_container_width=True)

st.markdown("---")

# Section 3: Acquisition Source Performance Table
st.markdown("<div class='corporate-header'>Acquisition source performance</div>", unsafe_allow_html=True)
if len(fl_cust) > 0:
    acq_ltv = fl_cust.groupby('acquisition_source').agg(
        customer_count=('customer_id', 'count'),
        avg_ltv=('lifetime_value', 'mean'),
        total_revenue=('lifetime_value', 'sum')
    ).reset_index().sort_values(by='total_revenue', ascending=False)
    
    st.dataframe(
        acq_ltv.style.format({
            "customer_count": "{:,}",
            "avg_ltv": "${:,.2f}",
            "total_revenue": "${:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )
