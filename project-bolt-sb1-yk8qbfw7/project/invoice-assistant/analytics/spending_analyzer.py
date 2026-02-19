import pandas as pd
from datetime import datetime, timedelta
import calendar

class SpendingAnalyzer:
    def __init__(self, db_manager):
        self.db = db_manager

    def get_monthly_total(self, year=None, month=None):
        if year is None or month is None:
            now = datetime.now()
            year = now.year
            month = now.month

        start_date = f"{year}-{month:02d}-01"
        last_day = calendar.monthrange(year, month)[1]
        end_date = f"{year}-{month:02d}-{last_day}"

        df = self.db.get_invoices_by_date_range(start_date, end_date)

        return df['amount'].sum() if not df.empty else 0.0

    def get_category_breakdown(self, start_date=None, end_date=None):
        if start_date and end_date:
            df = self.db.get_invoices_by_date_range(start_date, end_date)
        else:
            df = self.db.get_all_invoices()

        if df.empty:
            return pd.DataFrame(columns=['category', 'total', 'count'])

        category_totals = df.groupby('category').agg({
            'amount': ['sum', 'count']
        }).reset_index()

        category_totals.columns = ['category', 'total', 'count']
        category_totals = category_totals.sort_values('total', ascending=False)

        return category_totals

    def get_top_vendors(self, limit=5):
        df = self.db.get_all_invoices()

        if df.empty:
            return pd.DataFrame(columns=['vendor_name', 'total', 'count'])

        vendor_totals = df.groupby('vendor_name').agg({
            'amount': ['sum', 'count']
        }).reset_index()

        vendor_totals.columns = ['vendor_name', 'total', 'count']
        vendor_totals = vendor_totals.sort_values('total', ascending=False).head(limit)

        return vendor_totals

    def get_spending_trend(self, months=6):
        df = self.db.get_all_invoices()

        if df.empty:
            return pd.DataFrame(columns=['month', 'total'])

        df['invoice_date'] = pd.to_datetime(df['invoice_date'])
        df['month'] = df['invoice_date'].dt.to_period('M')

        monthly_spending = df.groupby('month')['amount'].sum().reset_index()
        monthly_spending['month'] = monthly_spending['month'].astype(str)

        return monthly_spending.tail(months)

    def get_average_invoice_amount(self):
        df = self.db.get_all_invoices()
        return df['amount'].mean() if not df.empty else 0.0

    def generate_spending_summary(self):
        df = self.db.get_all_invoices()

        if df.empty:
            return "No invoices found. Upload some invoices to get started!"

        now = datetime.now()
        current_month_total = self.get_monthly_total(now.year, now.month)

        last_month = now.month - 1 if now.month > 1 else 12
        last_month_year = now.year if now.month > 1 else now.year - 1
        last_month_total = self.get_monthly_total(last_month_year, last_month)

        if last_month_total > 0:
            change_pct = ((current_month_total - last_month_total) / last_month_total) * 100
        else:
            change_pct = 0

        category_breakdown = self.get_category_breakdown()
        top_category = category_breakdown.iloc[0]['category'] if not category_breakdown.empty else "N/A"

        top_vendors = self.get_top_vendors(3)
        most_frequent_vendor = top_vendors.iloc[0]['vendor_name'] if not top_vendors.empty else "N/A"

        avg_invoice = self.get_average_invoice_amount()
        total_invoices = len(df)

        summary = f"""
📊 **Spending Analysis Summary**

**This Month:**
- Total Spending: ${current_month_total:,.2f}
- Total Invoices: {total_invoices}
- Average Invoice: ${avg_invoice:,.2f}

**Trends:**
- {"📈" if change_pct > 0 else "📉"} Your spending {"increased" if change_pct > 0 else "decreased"} by {abs(change_pct):.1f}% compared to last month.

**Top Category:** {top_category}
**Most Frequent Vendor:** {most_frequent_vendor}

**Insights:**
"""

        if change_pct > 20:
            summary += f"- Your spending has increased significantly this month. Consider reviewing your expenses in {top_category}.\n"
        elif change_pct < -20:
            summary += f"- Great job! You've reduced your spending this month.\n"

        if not category_breakdown.empty and len(category_breakdown) > 0:
            top_cat_pct = (category_breakdown.iloc[0]['total'] / df['amount'].sum()) * 100
            summary += f"- You spend most on {top_category} ({top_cat_pct:.1f}% of total).\n"

        return summary
