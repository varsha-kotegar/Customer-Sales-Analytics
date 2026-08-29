"""
Unit tests for Core Analytics Metrics Engine
"""

import os
import sys
import pandas as pd
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.analytics.metrics import calculate_executive_kpis, calculate_funnel_metrics, calculate_sales_rep_leaderboard

DATA_RAW_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "raw")

@pytest.fixture
def sample_data():
    df_leads = pd.read_csv(os.path.join(DATA_RAW_DIR, "leads.csv"))
    df_customers = pd.read_csv(os.path.join(DATA_RAW_DIR, "customers.csv"))
    df_tx = pd.read_csv(os.path.join(DATA_RAW_DIR, "transactions.csv"))
    df_reps = pd.read_csv(os.path.join(DATA_RAW_DIR, "sales_representatives.csv"))
    return df_leads, df_customers, df_tx, df_reps

def test_executive_kpis_calculation(sample_data):
    df_leads, df_customers, df_tx, df_reps = sample_data
    kpis = calculate_executive_kpis(df_leads, df_customers, df_tx)
    
    assert kpis["total_leads"] == len(df_leads)
    assert kpis["total_customers"] == len(df_customers)
    assert 0 < kpis["conversion_rate"] < 100
    assert kpis["total_revenue"] > 0
    assert kpis["avg_order_value"] > 0

def test_funnel_metrics_progression(sample_data):
    df_leads, _, _, _ = sample_data
    df_funnel = calculate_funnel_metrics(df_leads)
    
    assert len(df_funnel) == 8
    # Lead count should decrease or stay equal at each subsequent stage
    counts = df_funnel['Count'].tolist()
    for i in range(len(counts) - 1):
        assert counts[i] >= counts[i+1], f"Funnel stage count increased at index {i}"

def test_sales_rep_leaderboard(sample_data):
    df_leads, _, _, df_reps = sample_data
    rep_df = calculate_sales_rep_leaderboard(df_leads, df_reps)
    
    assert len(rep_df) == len(df_reps)
    assert "rank" in rep_df.columns
    assert rep_df['total_revenue'].is_monotonic_decreasing
