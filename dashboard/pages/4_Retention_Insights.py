"""
Page 5 — Retention Analytics & Business Recommendations Dashboard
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
    calculate_cohort_matrix,
    format_compact_currency,
    format_compact_number,
    format_percentage
)
from src.insights.generator import generate_business_insights

st.set_page_config(page_title="Retention & Insights | SkillGlobe", layout="wide")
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
st.title("Retention & Business Insights")
st.caption(f"International Education Business | Retention Analysis & Key Findings | {start_d} to {end_d}")
st.markdown("---")

# Metrics Summary Row
cust_cnt = len(fl_cust)
active_cnt = len(fl_cust[fl_cust['retention_status'] == 'Active']) if cust_cnt > 0 else 0
churn_cnt = len(fl_cust[fl_cust['retention_status'] == 'Churned']) if cust_cnt > 0 else 0
repeat_cnt = len(fl_cust[fl_cust['total_orders'] > 1]) if cust_cnt > 0 else 0

ret_pct = (active_cnt / max(1, cust_cnt)) * 100
churn_pct = (churn_cnt / max(1, cust_cnt)) * 100
repeat_pct = (repeat_cnt / max(1, cust_cnt)) * 100
avg_ltv = fl_cust['lifetime_value'].mean() if cust_cnt > 0 else 0.0

c1, c2, c3, c4 = st.columns(4)
with c1:
    render_corporate_kpi_card("Retention Rate", format_percentage(ret_pct), neutral_subtext="Active Customers")
with c2:
    render_corporate_kpi_card("Churn Rate", format_percentage(churn_pct), neutral_subtext="Inactive >180 Days")
with c3:
    render_corporate_kpi_card("Repeat Purchase Rate", format_percentage(repeat_pct), neutral_subtext="2+ Course Purchases")
with c4:
    render_corporate_kpi_card("Average Customer LTV", format_compact_currency(avg_ltv), neutral_subtext="Per Customer")

st.markdown("---")

# Section 1: Cohort Retention Heatmap
st.markdown("<div class='corporate-header'>Cohort retention matrix (% active customers)</div>", unsafe_allow_html=True)

cohort_matrix = calculate_cohort_matrix(fl_cust, fl_tx)

if len(cohort_matrix) > 0:
    fig_cohort = px.imshow(
        cohort_matrix,
        labels=dict(x="Months Post Signup", y="Cohort Signup Month", color="Retention %"),
        x=cohort_matrix.columns.astype(str),
        y=cohort_matrix.index.astype(str),
        color_continuous_scale="Blues",
        text_auto=".1f"
    )
    fig_cohort.update_layout(template="plotly_white", height=380, margin=dict(l=20, r=20, t=20, b=20))
    st.plotly_chart(fig_cohort, use_container_width=True)
else:
    st.info("Insufficient data for cohort retention analysis.")

st.markdown("---")

# Section 2: New vs Returning Customer Trend & Follow-up Impact
c_b1, c_b2 = st.columns(2)

with c_b1:
    st.markdown("<div class='corporate-header'>New vs returning customer orders</div>", unsafe_allow_html=True)
    if len(fl_tx) > 0:
        fl_tx_copy = fl_tx.copy()
        fl_tx_copy['month'] = pd.to_datetime(fl_tx_copy['transaction_date']).dt.to_period('M').astype(str)
        m_type = fl_tx_copy.groupby(['month', 'order_type'])['transaction_id'].count().reset_index()
        fig_mtype = px.bar(m_type, x='month', y='transaction_id', color='order_type', barmode='stack',
                           color_discrete_sequence=['#2563EB', '#94A3B8'],
                           labels={'transaction_id': 'Orders', 'month': 'Month', 'order_type': 'Order Type'})
        fig_mtype.update_layout(template="plotly_white", height=320, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_mtype, use_container_width=True)

with c_b2:
    st.markdown("<div class='corporate-header'>Follow-up contact count vs conversion rate</div>", unsafe_allow_html=True)
    if len(fl_leads) > 0:
        fu_stats = fl_leads.groupby('follow_up_count').agg(
            total=('lead_id', 'count'),
            converted=('conversion_status', 'sum')
        ).reset_index()
        fu_stats['conv_rate'] = (fu_stats['converted'] / fu_stats['total']) * 100
        fig_fu = px.line(fu_stats, x='follow_up_count', y='conv_rate', markers=True, text_auto='.1f',
                         color_discrete_sequence=['#0F172A'],
                         labels={'follow_up_count': 'Follow-up Contacts', 'conv_rate': 'Conversion Rate (%)'})
        fig_fu.update_layout(template="plotly_white", height=320, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_fu, use_container_width=True)

st.markdown("---")

# Section 3: KEY FINDINGS
st.markdown("<div class='corporate-header'>KEY FINDINGS</div>", unsafe_allow_html=True)

insights_data = generate_business_insights(fl_leads, fl_cust, fl_tx, df_reps, df_products)

for idx, item in enumerate(insights_data["insights"], 1):
    st.markdown(f"**{idx}. [{item.get('category', 'General')}] {item['title']}**")
    st.markdown(item['detail'])

st.markdown("---")

# Section 4: BUSINESS RECOMMENDATIONS
st.markdown("<div class='corporate-header'>BUSINESS RECOMMENDATIONS</div>", unsafe_allow_html=True)

for idx, rec in enumerate(insights_data["recommendations"], 1):
    st.markdown(f"**Recommendation {idx}**: {rec}")
