import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta

class ExpensePredictor:
    def __init__(self, db_manager):
        self.db = db_manager

    def predict_next_month(self):
        monthly_data = self.db.get_monthly_spending()

        if monthly_data.empty or len(monthly_data) < 2:
            return {
                'prediction': 0.0,
                'confidence': 'low',
                'message': 'Not enough historical data for prediction. Need at least 2 months of data.'
            }

        monthly_data['month_num'] = range(len(monthly_data))

        X = monthly_data[['month_num']].values
        y = monthly_data['total'].values

        model = LinearRegression()
        model.fit(X, y)

        next_month_num = len(monthly_data)
        prediction = model.predict([[next_month_num]])[0]

        prediction = max(0, prediction)

        recent_avg = monthly_data.tail(3)['total'].mean()
        overall_avg = monthly_data['total'].mean()

        trend = 'increasing' if model.coef_[0] > 0 else 'decreasing'

        confidence = 'high' if len(monthly_data) >= 6 else 'medium' if len(monthly_data) >= 3 else 'low'

        message = f"""
🔮 **Next Month Expense Prediction**

**Predicted Spending:** ${prediction:,.2f}

**Historical Context:**
- Recent 3-month average: ${recent_avg:,.2f}
- Overall average: ${overall_avg:,.2f}
- Trend: {trend}

**Confidence Level:** {confidence.upper()}

**Recommendation:**
"""

        if prediction > recent_avg * 1.2:
            message += "- Your predicted spending is higher than recent months. Consider budgeting carefully."
        elif prediction < recent_avg * 0.8:
            message += "- Your predicted spending is lower than recent months. Good financial discipline!"
        else:
            message += "- Your spending is expected to remain stable."

        return {
            'prediction': prediction,
            'confidence': confidence,
            'message': message,
            'recent_avg': recent_avg,
            'overall_avg': overall_avg,
            'trend': trend
        }

    def predict_category_spending(self, category):
        df = self.db.get_all_invoices()

        if df.empty:
            return {
                'prediction': 0.0,
                'message': f'No data available for {category}'
            }

        category_df = df[df['category'] == category].copy()

        if category_df.empty:
            return {
                'prediction': 0.0,
                'message': f'No invoices found for category: {category}'
            }

        category_df['invoice_date'] = pd.to_datetime(category_df['invoice_date'])
        category_df['month'] = category_df['invoice_date'].dt.to_period('M')

        monthly_category = category_df.groupby('month')['amount'].sum().reset_index()

        if len(monthly_category) < 2:
            avg_spending = category_df['amount'].mean()
            return {
                'prediction': avg_spending,
                'message': f'Based on limited data, average {category} spending: ${avg_spending:,.2f}'
            }

        avg_monthly = monthly_category['amount'].mean()

        return {
            'prediction': avg_monthly,
            'message': f'Expected {category} spending next month: ${avg_monthly:,.2f}'
        }
