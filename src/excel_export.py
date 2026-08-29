"""
Excel Report Generator for SkillGlobe International
Outputs styled Customer_Sales_Analytics_Report.xlsx with KPI summaries, Pivot-ready data, and formatted tables.
"""

import os
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
OUTPUT_EXCEL_PATH = os.path.join(BASE_DIR, "excel", "Customer_Sales_Analytics_Report.xlsx")

def generate_excel_report():
    print(f"Generating Excel Analytics Report at {OUTPUT_EXCEL_PATH}...")
    os.makedirs(os.path.dirname(OUTPUT_EXCEL_PATH), exist_ok=True)

    # Load raw CSVs
    df_leads = pd.read_csv(os.path.join(DATA_RAW_DIR, "leads.csv"))
    df_customers = pd.read_csv(os.path.join(DATA_RAW_DIR, "customers.csv"))
    df_products = pd.read_csv(os.path.join(DATA_RAW_DIR, "products.csv"))
    df_reps = pd.read_csv(os.path.join(DATA_RAW_DIR, "sales_representatives.csv"))
    df_tx = pd.read_csv(os.path.join(DATA_RAW_DIR, "transactions.csv"))

    # Create Excel Writer with openpyxl
    writer = pd.ExcelWriter(OUTPUT_EXCEL_PATH, engine="openpyxl")
    workbook = writer.book

    # ---------------------------------------------------------
    # SHEET 1: EXECUTIVE SUMMARY TABLE
    # ---------------------------------------------------------
    total_leads = len(df_leads)
    total_customers = len(df_customers)
    total_conversions = df_leads['conversion_status'].sum()
    conv_rate = (total_conversions / total_leads * 100) if total_leads > 0 else 0
    total_revenue = df_tx['amount'].sum()
    avg_aov = df_tx['amount'].mean()
    avg_ltv = df_customers['lifetime_value'].mean()
    repeat_rate = (len(df_customers[df_customers['total_orders'] > 1]) / total_customers * 100)

    exec_kpis = pd.DataFrame([
        {"Metric": "Total Leads Analyzed", "Value": total_leads, "Format": "{:,}"},
        {"Metric": "Total Customers Acquired", "Value": total_customers, "Format": "{:,}"},
        {"Metric": "Overall Conversion Rate %", "Value": round(conv_rate, 2), "Format": "{:.2f}%"},
        {"Metric": "Total Revenue Generated", "Value": round(total_revenue, 2), "Format": "${:,.2f}"},
        {"Metric": "Average Order Value (AOV)", "Value": round(avg_aov, 2), "Format": "${:,.2f}"},
        {"Metric": "Average Customer LTV", "Value": round(avg_ltv, 2), "Format": "${:,.2f}"},
        {"Metric": "Repeat Purchase Rate %", "Value": round(repeat_rate, 2), "Format": "{:.2f}%"}
    ])

    exec_kpis.to_excel(writer, sheet_name="Executive Summary", index=False, startrow=3)

    # ---------------------------------------------------------
    # SHEET 2: SALES REP PERFORMANCE
    # ---------------------------------------------------------
    rep_perf = df_leads.groupby('sales_rep_id').agg(
        total_leads=('lead_id', 'count'),
        qualified_leads=('funnel_stage', lambda s: s.isin(['Qualified', 'Demo Booked', 'Demo Completed', 'Follow-up', 'Negotiation', 'Converted']).sum()),
        conversions=('conversion_status', 'sum'),
        total_revenue=('actual_revenue', 'sum')
    ).reset_index()
    rep_perf = rep_perf.merge(df_reps[['sales_rep_id', 'name', 'tier', 'region']], on='sales_rep_id')
    rep_perf['conversion_rate_%'] = round((rep_perf['conversions'] / rep_perf['total_leads']) * 100, 2)
    rep_perf['avg_deal_value'] = round(rep_perf['total_revenue'] / rep_perf['conversions'].replace(0, pd.NA), 2).fillna(0)
    rep_perf = rep_perf.sort_values(by='total_revenue', ascending=False)
    
    rep_perf[['name', 'tier', 'region', 'total_leads', 'qualified_leads', 'conversions', 'conversion_rate_%', 'total_revenue', 'avg_deal_value']].to_excel(
        writer, sheet_name="Sales Rep Performance", index=False
    )

    # ---------------------------------------------------------
    # SHEET 3: LEAD SOURCE PERFORMANCE
    # ---------------------------------------------------------
    src_perf = df_leads.groupby('lead_source').agg(
        total_leads=('lead_id', 'count'),
        conversions=('conversion_status', 'sum'),
        total_revenue=('actual_revenue', 'sum')
    ).reset_index()
    src_perf['conversion_rate_%'] = round((src_perf['conversions'] / src_perf['total_leads']) * 100, 2)
    src_perf['revenue_per_lead'] = round(src_perf['total_revenue'] / src_perf['total_leads'], 2)
    src_perf = src_perf.sort_values(by='total_revenue', ascending=False)

    src_perf.to_excel(writer, sheet_name="Lead Source Performance", index=False)

    # ---------------------------------------------------------
    # SHEET 4: REGIONAL PERFORMANCE
    # ---------------------------------------------------------
    reg_perf = df_leads.groupby(['region', 'country']).agg(
        total_leads=('lead_id', 'count'),
        conversions=('conversion_status', 'sum'),
        total_revenue=('actual_revenue', 'sum')
    ).reset_index()
    reg_perf['conversion_rate_%'] = round((reg_perf['conversions'] / reg_perf['total_leads']) * 100, 2)
    reg_perf['avg_order_value'] = round(reg_perf['total_revenue'] / reg_perf['conversions'].replace(0, pd.NA), 2).fillna(0)
    reg_perf = reg_perf.sort_values(by='total_revenue', ascending=False)

    reg_perf.to_excel(writer, sheet_name="Regional Performance", index=False)

    # ---------------------------------------------------------
    # SHEET 5 & 6: RAW DATASETS
    # ---------------------------------------------------------
    df_customers.to_excel(writer, sheet_name="Raw Customers", index=False)
    df_tx.head(5000).to_excel(writer, sheet_name="Raw Transactions", index=False)

    # Save workbook
    writer.close()
    print("Excel report generated successfully!")

if __name__ == "__main__":
    generate_excel_report()
