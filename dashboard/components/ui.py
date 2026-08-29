"""
Corporate BI UI Components & Styling for Dashboard
Clean, restrained, professional styling inspired by Power BI & enterprise BI applications.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

CUSTOM_CSS = """
<style>
    /* Global Application Theme Overrides */
    .stApp {
        background-color: #F8FAFC;
        color: #0F172A;
    }
    
    /* Clean Corporate Metric Card Styling */
    .corporate-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 16px 20px;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
        margin-bottom: 12px;
    }
    .corporate-card-title {
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        color: #64748B;
        letter-spacing: 0.05em;
        margin-bottom: 4px;
    }
    .corporate-card-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #0F172A;
        line-height: 1.2;
    }
    .corporate-card-sub {
        font-size: 0.78rem;
        font-weight: 500;
        margin-top: 6px;
        color: #16A34A;
    }
    .corporate-card-sub-neg {
        font-size: 0.78rem;
        font-weight: 500;
        margin-top: 6px;
        color: #DC2626;
    }
    .corporate-card-sub-neutral {
        font-size: 0.78rem;
        font-weight: 500;
        margin-top: 6px;
        color: #64748B;
    }

    /* Clean Section & Table Headers */
    .corporate-header {
        font-size: 1.15rem;
        font-weight: 700;
        color: #0F172A;
        margin-top: 10px;
        margin-bottom: 12px;
        border-bottom: 2px solid #E2E8F0;
        padding-bottom: 6px;
    }

    /* Sidebar Styling Clean Up */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E2E8F0;
    }
    
    /* Remove padding & streamline header space */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
</style>
"""

def inject_custom_css():
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_corporate_kpi_card(title, value, delta_text=None, is_positive=True, neutral_subtext=None):
    """Renders a clean, unadorned corporate KPI card."""
    if delta_text:
        sub_class = "corporate-card-sub" if is_positive else "corporate-card-sub-neg"
        sub_html = f'<div class="{sub_class}">{delta_text}</div>'
    elif neutral_subtext:
        sub_html = f'<div class="corporate-card-sub-neutral">{neutral_subtext}</div>'
    else:
        sub_html = ''

    html = f"""
    <div class="corporate-card">
        <div class="corporate-card-title">{title}</div>
        <div class="corporate-card-value">{value}</div>
        {sub_html}
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def get_global_sidebar_filters(df_leads, df_products, df_reps):
    st.sidebar.markdown("### SkillGlobe International")
    st.sidebar.caption("Sales & Customer Analytics")
    st.sidebar.markdown("---")

    st.sidebar.markdown("#### FILTERS")

    # Date Filter
    min_date = pd.to_datetime(df_leads['lead_date']).min().date()
    max_date = pd.to_datetime(df_leads['lead_date']).max().date()
    
    date_range = st.sidebar.date_input(
        "Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    # Region
    regions = ["All"] + sorted(list(df_leads['region'].unique()))
    selected_region = st.sidebar.selectbox("Region", options=regions)

    if selected_region != "All":
        countries = ["All"] + sorted(list(df_leads[df_leads['region'] == selected_region]['country'].unique()))
    else:
        countries = ["All"] + sorted(list(df_leads['country'].unique()))
    selected_country = st.sidebar.selectbox("Country", options=countries)

    # Lead Source
    sources = ["All"] + sorted(list(df_leads['lead_source'].unique()))
    selected_source = st.sidebar.selectbox("Lead Source", options=sources)

    # Course / Product
    course_opts = ["All"] + list(df_products['course_id'].unique())
    course_labels = {cid: (f"{df_products[df_products['course_id']==cid]['course_name'].values[0]}" if cid != "All" else "All Courses") for cid in course_opts}
    selected_course = st.sidebar.selectbox("Course", options=course_opts, format_func=lambda x: course_labels[x])

    # Customer Segment
    segments = ["All", "High Value", "Growth", "New", "At Risk", "Low Engagement"]
    selected_segment = st.sidebar.selectbox("Customer Segment", options=segments)

    # Sales Rep
    rep_opts = ["All"] + list(df_reps['sales_rep_id'].unique())
    rep_labels = {rid: (f"{df_reps[df_reps['sales_rep_id']==rid]['name'].values[0]}" if rid != "All" else "All Sales Representatives") for rid in rep_opts}
    selected_rep = st.sidebar.selectbox("Sales Representative", options=rep_opts, format_func=lambda x: rep_labels[x])

    return {
        "date_range": date_range if isinstance(date_range, tuple) and len(date_range) == 2 else (min_date, max_date),
        "region": selected_region,
        "country": selected_country,
        "lead_source": selected_source,
        "course": selected_course,
        "customer_segment": selected_segment,
        "sales_rep": selected_rep
    }
