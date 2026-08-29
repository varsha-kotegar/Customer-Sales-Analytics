"""
Unit tests for Synthetic Data Generator
"""

import os
import pandas as pd
import pytest

DATA_RAW_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "raw")

def test_raw_csv_files_exist():
    required_files = ["leads.csv", "customers.csv", "products.csv", "sales_representatives.csv", "interactions.csv", "transactions.csv"]
    for fname in required_files:
        path = os.path.join(DATA_RAW_DIR, fname)
        assert os.path.exists(path), f"Missing raw CSV file: {fname}"

def test_leads_data_integrity():
    df_leads = pd.read_csv(os.path.join(DATA_RAW_DIR, "leads.csv"))
    assert len(df_leads) >= 10000, "Leads count should be at least 10,000"
    assert df_leads['lead_id'].nunique() == len(df_leads), "Lead IDs must be unique primary keys"
    assert df_leads['conversion_status'].isin([0, 1]).all(), "Conversion status must be 0 or 1"
    
    # Check valid regions
    expected_regions = {"North America", "Europe", "Asia-Pacific", "Middle East", "South Asia"}
    assert set(df_leads['region'].unique()).issubset(expected_regions)

def test_customers_and_transactions_consistency():
    df_cust = pd.read_csv(os.path.join(DATA_RAW_DIR, "customers.csv"))
    df_tx = pd.read_csv(os.path.join(DATA_RAW_DIR, "transactions.csv"))

    assert len(df_cust) > 0
    assert len(df_tx) >= len(df_cust)
    
    # Foreign key check: all customers in transactions must exist in customers table
    cust_ids = set(df_cust['customer_id'])
    tx_cust_ids = set(df_tx['customer_id'])
    assert tx_cust_ids.issubset(cust_ids), "Transaction customer_ids must exist in customers table"
