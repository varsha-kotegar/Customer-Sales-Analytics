"""
Database Connection & Management Module
Supports SQLite (embedded local fallback) and PostgreSQL.
"""

import os
import sqlite3
import pandas as pd
from sqlalchemy import create_engine, text

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DATA_RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
SQLITE_DB_PATH = os.path.join(BASE_DIR, "data", "analytics.db")

class DatabaseManager:
    def __init__(self, pg_url=None):
        self.pg_url = pg_url or os.getenv("DATABASE_URL")
        self.use_pg = bool(self.pg_url)
        
        if self.use_pg:
            self.engine = create_engine(self.pg_url)
        else:
            self.db_path = SQLITE_DB_PATH

    def get_connection(self):
        if self.use_pg:
            return self.engine.connect()
        else:
            return sqlite3.connect(self.db_path)

    def init_db(self, force_reload=False):
        """Initializes database tables from raw CSVs if not present."""
        if not self.use_pg and (not os.path.exists(self.db_path) or force_reload):
            print(f"Initializing SQLite database at {self.db_path}...")
            conn = sqlite3.connect(self.db_path)
            
            tables = ["products", "sales_representatives", "customers", "leads", "interactions", "transactions"]
            for tbl in tables:
                csv_path = os.path.join(DATA_RAW_DIR, f"{tbl if tbl != 'sales_representatives' else 'sales_representatives'}.csv")
                if os.path.exists(csv_path):
                    df = pd.read_csv(csv_path)
                    df.to_sql(tbl, conn, if_exists="replace", index=False)
                    print(f" Loaded {tbl}: {len(df):,} rows")
            
            # Create indexes in SQLite
            cursor = conn.cursor()
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_leads_date ON leads(lead_date);")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_leads_source ON leads(lead_source);")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_leads_region ON leads(region);")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(transaction_date);")
            conn.commit()
            conn.close()
            print("SQLite initialization complete!")

    def run_query(self, query_str, params=None):
        """Executes a SQL query and returns a pandas DataFrame."""
        if not os.path.exists(self.db_path) and not self.use_pg:
            self.init_db()

        conn = self.get_connection()
        try:
            if self.use_pg:
                df = pd.read_sql_query(text(query_str), conn, params=params)
            else:
                df = pd.read_sql_query(query_str, conn, params=params or ())
            return df
        finally:
            conn.close()

# Global Instance
db = DatabaseManager()

if __name__ == "__main__":
    db.init_db(force_reload=True)
    res = db.run_query("SELECT COUNT(*) as lead_count FROM leads;")
    print("Test Query Result:", res)
