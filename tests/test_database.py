"""
Unit tests for Database Manager & SQL Query Execution
"""

import os
import sys
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.database.db_manager import db

def test_database_connection_and_table_queries():
    res = db.run_query("SELECT COUNT(*) as cnt FROM leads;")
    assert len(res) == 1
    assert res['cnt'].iloc[0] >= 10000

def test_sql_preset_queries_execution():
    query_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sql", "queries")
    sql_files = [f for f in os.listdir(query_dir) if f.endswith(".sql")]
    
    assert len(sql_files) >= 10, "Should have at least 10 pre-packaged SQL query files"
    
    for sql_file in sql_files:
        path = os.path.join(query_dir, sql_file)
        with open(path, "r", encoding="utf-8") as f:
            query_str = f.read()
        
        df_res = db.run_query(query_str)
        assert df_res is not None, f"SQL Query failed execution: {sql_file}"
        assert len(df_res) >= 0
