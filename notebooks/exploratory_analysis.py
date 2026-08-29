"""
Exploratory Data Analysis Script
Calculates statistical correlations, distributions, and generates analytical summaries.
"""

import os
import pandas as pd
import numpy as np

DATA_RAW_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "raw")

def run_eda():
    df_leads = pd.read_csv(os.path.join(DATA_RAW_DIR, "leads.csv"))
    df_cust = pd.read_csv(os.path.join(DATA_RAW_DIR, "customers.csv"))
    df_tx = pd.read_csv(os.path.join(DATA_RAW_DIR, "transactions.csv"))

    print("==================================================")
    print(" SKILLGLOBE EXPLORATORY DATA ANALYSIS (EDA)")
    print("==================================================")

    # 1. Conversion Rate by Lead Source
    src_conv = df_leads.groupby('lead_source').agg(
        leads=('lead_id', 'count'),
        converted=('conversion_status', 'sum'),
        revenue=('actual_revenue', 'sum')
    )
    src_conv['conv_rate_%'] = (src_conv['converted'] / src_conv['leads']) * 100
    src_conv['rev_per_lead'] = src_conv['revenue'] / src_conv['leads']
    print("\n--- 1. Lead Source Conversion Performance ---")
    print(src_conv.sort_values(by='conv_rate_%', ascending=False))

    # 2. Regional AOV & Revenue Comparison
    reg_summary = df_leads.groupby('country').agg(
        leads=('lead_id', 'count'),
        converted=('conversion_status', 'sum'),
        revenue=('actual_revenue', 'sum')
    )
    reg_summary['conv_rate_%'] = (reg_summary['converted'] / reg_summary['leads']) * 100
    reg_summary['aov'] = reg_summary['revenue'] / reg_summary['converted'].replace(0, np.nan)
    print("\n--- 2. Regional Performance Summary ---")
    print(reg_summary.sort_values(by='revenue', ascending=False))

    # 3. Statistical Correlation Matrix
    corr_followup = df_leads['follow_up_count'].corr(df_leads['conversion_status'])
    corr_discount = df_tx['discount_pct'].corr(df_tx['amount'])

    print("\n--- 3. Key Statistical Correlations ---")
    print(f"Follow-up Touchpoints vs Conversion: r = {corr_followup:.4f}")
    print(f"Discount % vs Transaction Amount:    r = {corr_discount:.4f}")

if __name__ == "__main__":
    run_eda()
