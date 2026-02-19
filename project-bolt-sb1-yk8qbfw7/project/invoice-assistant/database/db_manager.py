import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

class DatabaseManager:
    def __init__(self, db_path="invoice_data.db"):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        schema_path = Path(__file__).parent / "schema.sql"

        with open(schema_path, 'r') as f:
            schema = f.read()

        conn.executescript(schema)
        conn.commit()
        conn.close()

    def insert_invoice(self, vendor_name, amount, invoice_date, category, raw_text="", file_name="", notes=""):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO invoices (vendor_name, amount, invoice_date, category, raw_text, file_name, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (vendor_name, amount, invoice_date, category, raw_text, file_name, notes))

        conn.commit()
        invoice_id = cursor.lastrowid
        conn.close()

        return invoice_id

    def get_all_invoices(self):
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("SELECT * FROM invoices ORDER BY invoice_date DESC", conn)
        conn.close()
        return df

    def get_invoices_by_date_range(self, start_date, end_date):
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("""
            SELECT * FROM invoices
            WHERE invoice_date BETWEEN ? AND ?
            ORDER BY invoice_date DESC
        """, conn, params=(start_date, end_date))
        conn.close()
        return df

    def get_invoices_by_category(self, category):
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("""
            SELECT * FROM invoices
            WHERE category = ?
            ORDER BY invoice_date DESC
        """, conn, params=(category,))
        conn.close()
        return df

    def get_total_by_category(self):
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("""
            SELECT category, SUM(amount) as total, COUNT(*) as count
            FROM invoices
            GROUP BY category
            ORDER BY total DESC
        """, conn)
        conn.close()
        return df

    def get_monthly_spending(self):
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("""
            SELECT
                strftime('%Y-%m', invoice_date) as month,
                SUM(amount) as total
            FROM invoices
            GROUP BY month
            ORDER BY month
        """, conn)
        conn.close()
        return df

    def execute_query(self, query):
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
