"""
Page 4 — Combined Product & Regional Performance Dashboard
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

st.set_page_config(page_title="Product & Regional Performance | SkillGlobe", layout="wide")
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
st.title("Product & Regional Performance")
st.caption(f"International Education Business | Course Catalog & Cross-Border Market Performance | {start_d} to {end_d}")
st.markdown("---")

# =========================================================
# SECTION 1: PRODUCT / COURSE ANALYTICS
# =========================================================
st.markdown("<div class='corporate-header'>PRODUCT PERFORMANCE</div>", unsafe_allow_html=True)

if len(fl_tx) > 0:
    tx_prod = fl_tx.merge(df_products, on='course_id', how='left')
else:
    tx_prod = pd.DataFrame()

c_p1, c_p2 = st.columns(2)

with c_p1:
    st.markdown("<div class='corporate-header'>Which courses drive sales?</div>", unsafe_allow_html=True)
    if len(tx_prod) > 0:
        crs_rev = tx_prod.groupby('course_name')['amount'].sum().reset_index().sort_values(by='amount', ascending=True)
        fig_crs = px.bar(crs_rev, y='course_name', x='amount', orientation='h', text_auto='$,.0f',
                         color_discrete_sequence=['#1E40AF'], labels={'amount': 'Revenue ($)', 'course_name': 'Course'})
        fig_crs.update_layout(template="plotly_white", height=300, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_crs, use_container_width=True)

with c_p2:
    st.markdown("<div class='corporate-header'>Average deal price vs catalog base price</div>", unsafe_allow_html=True)
    if len(tx_prod) > 0:
        course_stats = tx_prod.groupby(['course_name', 'base_price']).agg(
            avg_deal_price=('amount', 'mean')
        ).reset_index()
        price_comp = course_stats.melt(id_vars='course_name')
        fig_price = px.bar(price_comp, x='course_name', y='value', color='variable', barmode='group',
                           labels={'value': 'Price ($)', 'course_name': 'Course', 'variable': 'Price Type'},
                           color_discrete_map={'base_price': '#94A3B8', 'avg_deal_price': '#2563EB'})
        fig_price.update_layout(template="plotly_white", height=300, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_price, use_container_width=True)

# Product Table
if len(fl_leads) > 0:
    st.markdown("<div class='corporate-header'>Course catalog performance metrics</div>", unsafe_allow_html=True)
    course_lead_stats = fl_leads.merge(df_products, left_on='course_interest_id', right_on='course_id', how='left').groupby(['course_name', 'category', 'base_price']).agg(
        total_leads=('lead_id', 'count'),
        converted=('conversion_status', 'sum'),
        total_rev=('actual_revenue', 'sum')
    ).reset_index()
    
    total_rev_all = max(1.0, course_lead_stats['total_rev'].sum())
    course_lead_stats['conversion_rate_%'] = (course_lead_stats['converted'] / course_lead_stats['total_leads']) * 100
    course_lead_stats['revenue_share_%'] = (course_lead_stats['total_rev'] / total_rev_all) * 100
    course_lead_stats = course_lead_stats.sort_values(by='total_rev', ascending=False)

    st.dataframe(
        course_lead_stats.style.format({
            "base_price": "${:,.2f}",
            "total_leads": "{:,}",
            "converted": "{:,}",
            "conversion_rate_%": "{:.1f}%",
            "total_rev": "${:,.2f}",
            "revenue_share_%": "{:.1f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

st.markdown("---")

# =========================================================
# SECTION 2: REGIONAL ANALYTICS
# =========================================================
st.markdown("<div class='corporate-header'>REGIONAL PERFORMANCE</div>", unsafe_allow_html=True)

if len(fl_leads) > 0:
    reg_summary = fl_leads.groupby('country').agg(
        total_leads=('lead_id', 'count'),
        conversions=('conversion_status', 'sum'),
        total_revenue=('actual_revenue', 'sum')
    ).reset_index()
    reg_summary['conv_rate'] = (reg_summary['conversions'] / reg_summary['total_leads']) * 100

c_r1, c_r2 = st.columns(2)

with c_r1:
    st.markdown("<div class='corporate-header'>Which countries generate top revenue?</div>", unsafe_allow_html=True)
    if len(fl_leads) > 0:
        fig_cnt_bar = px.bar(reg_summary.sort_values(by='total_revenue', ascending=True),
                             y='country', x='total_revenue', orientation='h', text_auto='$,.0f',
                             color_discrete_sequence=['#2563EB'], labels={'total_revenue': 'Revenue ($)', 'country': 'Country'})
        fig_cnt_bar.update_layout(template="plotly_white", height=300, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_cnt_bar, use_container_width=True)

with c_r2:
    st.markdown("<div class='corporate-header'>Conversion rate by country</div>", unsafe_allow_html=True)
    if len(fl_leads) > 0:
        fig_cnt_conv = px.bar(reg_summary.sort_values(by='conv_rate', ascending=True),
                              y='country', x='conv_rate', orientation='h', text_auto='.1f',
                              color_discrete_sequence=['#0F172A'], labels={'conv_rate': 'Conversion Rate (%)', 'country': 'Country'})
        fig_cnt_conv.update_layout(template="plotly_white", height=300, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_cnt_conv, use_container_width=True)

# Regional Table
if len(fl_leads) > 0:
    st.markdown("<div class='corporate-header'>Regional performance matrix</div>", unsafe_allow_html=True)
    full_reg_matrix = fl_leads.groupby(['region', 'country']).agg(
        total_leads=('lead_id', 'count'),
        qualified_leads=('funnel_stage', lambda s: s.isin(['Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted']).sum()),
        conversions=('conversion_status', 'sum'),
        total_revenue=('actual_revenue', 'sum')
    ).reset_index()

    full_reg_matrix['conversion_rate_%'] = (full_reg_matrix['conversions'] / full_reg_matrix['total_leads']) * 100
    full_reg_matrix['avg_order_value'] = full_reg_matrix['total_revenue'] / full_reg_matrix['conversions'].replace(0, pd.NA)
    full_reg_matrix['avg_order_value'] = full_reg_matrix['avg_order_value'].fillna(0)
    full_reg_matrix = full_reg_matrix.sort_values(by='total_revenue', ascending=False)

    st.dataframe(
        full_reg_matrix.style.format({
            "total_leads": "{:,}",
            "qualified_leads": "{:,}",
            "conversions": "{:,}",
            "conversion_rate_%": "{:.1f}%",
            "total_revenue": "${:,.2f}",
            "avg_order_value": "${:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )
