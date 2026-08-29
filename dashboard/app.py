"""
Main Entry Point — Executive Overview Dashboard
SkillGlobe International — Sales & Customer Analytics Platform
Run with: streamlit run dashboard/app.py
"""

import sys
import os
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Add project root to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.database.db_manager import db
from dashboard.components.ui import inject_custom_css, render_corporate_kpi_card, get_global_sidebar_filters
from src.analytics.metrics import (
    filter_datasets, 
    calculate_executive_kpis, 
    calculate_funnel_metrics,
    format_compact_currency,
    format_compact_number,
    format_percentage
)

st.set_page_config(
    page_title="Customer & Sales Analytics | SkillGlobe",
    layout="wide",
    initial_sidebar_state="expanded"
)

inject_custom_css()

# Data Loader with Streamlit Caching
@st.cache_data(ttl=3600)
def load_all_datasets():
    db.init_db()
    df_leads = db.run_query("SELECT * FROM leads;")
    df_customers = db.run_query("SELECT * FROM customers;")
    df_products = db.run_query("SELECT * FROM products;")
    df_reps = db.run_query("SELECT * FROM sales_representatives;")
    df_interactions = db.run_query("SELECT * FROM interactions;")
    df_tx = db.run_query("SELECT * FROM transactions;")
    return df_leads, df_customers, df_products, df_reps, df_interactions, df_tx

# Load datasets
df_leads, df_customers, df_products, df_reps, df_interactions, df_tx = load_all_datasets()

# Render Global Filters
filters = get_global_sidebar_filters(df_leads, df_products, df_reps)
fl_leads, fl_cust, fl_tx = filter_datasets(df_leads, df_customers, df_tx, filters)

start_d, end_d = filters["date_range"]

# Main Corporate Header
st.title("Customer & Sales Analytics")
st.caption(f"International Education Business | {start_d} to {end_d}")
st.markdown("---")

# Executive KPIs Row (6 Compact Cards)
kpis = calculate_executive_kpis(fl_leads, fl_cust, fl_tx)

c1, c2, c3, c4, c5, c6 = st.columns(6)

with c1:
    rev_str = format_compact_currency(kpis['total_revenue'])
    rev_delta = f"↑ {kpis['revenue_delta_pct']:+.1f}% vs prev period" if kpis['revenue_delta_pct'] else None
    render_corporate_kpi_card("Total Revenue", rev_str, delta_text=rev_delta, is_positive=True)

with c2:
    leads_str = format_compact_number(kpis['total_leads'])
    leads_delta = f"↑ {kpis['leads_delta_pct']:+.1f}% vs prev period" if kpis['leads_delta_pct'] else None
    render_corporate_kpi_card("Total Leads", leads_str, delta_text=leads_delta, is_positive=True)

with c3:
    cust_str = format_compact_number(kpis['total_customers'])
    render_corporate_kpi_card("Converted Customers", cust_str, neutral_subtext="Closed Won")

with c4:
    conv_str = format_percentage(kpis['conversion_rate'])
    conv_delta = f"↑ {kpis['conv_delta_pp']:+.1f} pp vs prev period" if kpis['conv_delta_pp'] else None
    render_corporate_kpi_card("Conversion Rate", conv_str, delta_text=conv_delta, is_positive=True)

with c5:
    aov_str = format_compact_currency(kpis['avg_order_value'])
    render_corporate_kpi_card("Average Order Value", aov_str, neutral_subtext="Per Transaction")

with c6:
    ret_str = format_percentage(kpis['retention_rate'])
    render_corporate_kpi_card("Retention Rate", ret_str, neutral_subtext="Active Customers")

st.markdown("---")

# Row 1: Revenue Trend & Sales Funnel
r1_c1, r1_c2 = st.columns(2)

with r1_c1:
    st.markdown("<div class='corporate-header'>Which months generate peak revenue?</div>", unsafe_allow_html=True)
    if len(fl_tx) > 0:
        fl_tx_copy = fl_tx.copy()
        fl_tx_copy['month'] = pd.to_datetime(fl_tx_copy['transaction_date']).dt.to_period('M').astype(str)
        m_rev = fl_tx_copy.groupby('month')['amount'].sum().reset_index()
        fig_rev = px.line(m_rev, x='month', y='amount', markers=True, 
                          color_discrete_sequence=['#1E40AF'], labels={'amount': 'Revenue ($)', 'month': 'Month'})
        fig_rev.update_layout(template="plotly_white", height=320, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_rev, use_container_width=True)
    else:
        st.info("No transaction data available.")

with r1_c2:
    st.markdown("<div class='corporate-header'>Where do leads drop off in the sales funnel?</div>", unsafe_allow_html=True)
    if len(fl_leads) > 0:
        df_funnel = calculate_funnel_metrics(fl_leads)
        fig_funnel = go.Figure(go.Funnel(
            y=df_funnel['Stage'],
            x=df_funnel['Count'],
            textinfo="value+percent initial",
            marker=dict(color=["#1E3A8A", "#1E40AF", "#2563EB", "#3B82F6", "#60A5FA", "#93C5FD", "#CBD5E1", "#059669"])
        ))
        fig_funnel.update_layout(template="plotly_white", height=320, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_funnel, use_container_width=True)

st.markdown("---")

# Row 2: Revenue by Region & Lead Source Conversion
r2_c1, r2_c2 = st.columns(2)

with r2_c1:
    st.markdown("<div class='corporate-header'>Which regions are driving revenue?</div>", unsafe_allow_html=True)
    if len(fl_tx) > 0:
        reg_rev = fl_tx.groupby('region')['amount'].sum().reset_index().sort_values(by='amount', ascending=False)
        fig_reg = px.bar(reg_rev, x='region', y='amount', text_auto='$,.0f',
                         color_discrete_sequence=['#2563EB'], labels={'amount': 'Revenue ($)', 'region': 'Region'})
        fig_reg.update_layout(template="plotly_white", height=300, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_reg, use_container_width=True)

with r2_c2:
    st.markdown("<div class='corporate-header'>Which channels generate converting leads?</div>", unsafe_allow_html=True)
    if len(fl_leads) > 0:
        src_conv = fl_leads.groupby('lead_source').agg(
            total=('lead_id', 'count'),
            converted=('conversion_status', 'sum')
        ).reset_index()
        src_conv['conv_rate'] = (src_conv['converted'] / src_conv['total']) * 100
        src_conv = src_conv.sort_values(by='conv_rate', ascending=True)
        fig_src = px.bar(src_conv, y='lead_source', x='conv_rate', orientation='h', text_auto='.1f',
                         color_discrete_sequence=['#0F172A'], labels={'conv_rate': 'Conversion Rate (%)', 'lead_source': 'Lead Source'})
        fig_src.update_layout(template="plotly_white", height=300, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_src, use_container_width=True)

st.markdown("---")

# Row 3: Course Performance & Customer Segment Distribution
r3_c1, r3_c2 = st.columns(2)

with r3_c1:
    st.markdown("<div class='corporate-header'>Which courses drive sales?</div>", unsafe_allow_html=True)
    if len(fl_tx) > 0:
        tx_p = fl_tx.merge(df_products, on='course_id', how='left')
        crs_rev = tx_p.groupby('course_name')['amount'].sum().reset_index().sort_values(by='amount', ascending=True)
        fig_crs = px.bar(crs_rev, y='course_name', x='amount', orientation='h', text_auto='$,.0f',
                         color_discrete_sequence=['#475569'], labels={'amount': 'Revenue ($)', 'course_name': 'Course'})
        fig_crs.update_layout(template="plotly_white", height=300, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_crs, use_container_width=True)

with r3_c2:
    st.markdown("<div class='corporate-header'>How are customers distributed across segments?</div>", unsafe_allow_html=True)
    if len(fl_cust) > 0:
        seg_counts = fl_cust['customer_segment'].value_counts().reset_index()
        seg_counts.columns = ['Segment', 'Count']
        fig_seg = px.pie(seg_counts, names='Segment', values='Count', hole=0.4,
                         color_discrete_sequence=['#1E40AF', '#2563EB', '#60A5FA', '#CBD5E1', '#94A3B8'])
        fig_seg.update_layout(template="plotly_white", height=300, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_seg, use_container_width=True)
