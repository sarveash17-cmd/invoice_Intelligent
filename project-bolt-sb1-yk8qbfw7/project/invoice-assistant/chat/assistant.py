import openai
import os
from dotenv import load_dotenv
import re
from datetime import datetime, timedelta

load_dotenv()

class ChatAssistant:
    def __init__(self, db_manager, analyzer, predictor):
        self.db = db_manager
        self.analyzer = analyzer
        self.predictor = predictor

        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key:
            openai.api_key = openai_key
            self.use_llm = True
        else:
            self.use_llm = False

    def understand_query(self, question):
        question_lower = question.lower()

        intents = {
            'total_spending': ['how much', 'total', 'spent', 'spending'],
            'category': ['category', 'food', 'shopping', 'transport', 'utilities'],
            'vendor': ['vendor', 'where', 'which store', 'which shop'],
            'prediction': ['predict', 'forecast', 'next month', 'future', 'expect'],
            'summary': ['summary', 'overview', 'analysis', 'habit', 'pattern'],
            'top_expenses': ['top', 'most', 'biggest', 'highest', 'largest'],
        }

        detected_intent = 'general'
        for intent, keywords in intents.items():
            if any(kw in question_lower for kw in keywords):
                detected_intent = intent
                break

        return detected_intent

    def handle_total_spending_query(self, question):
        question_lower = question.lower()

        if 'this month' in question_lower:
            now = datetime.now()
            total = self.analyzer.get_monthly_total(now.year, now.month)
            return f"This month, you've spent **${total:,.2f}** so far."

        elif 'last month' in question_lower:
            now = datetime.now()
            last_month = now.month - 1 if now.month > 1 else 12
            last_year = now.year if now.month > 1 else now.year - 1
            total = self.analyzer.get_monthly_total(last_year, last_month)
            return f"Last month, you spent **${total:,.2f}**."

        else:
            df = self.db.get_all_invoices()
            total = df['amount'].sum() if not df.empty else 0
            return f"Your total spending across all invoices is **${total:,.2f}**."

    def handle_category_query(self, question):
        question_lower = question.lower()

        categories = {
            'food': 'Food & Dining',
            'shopping': 'Shopping',
            'transport': 'Transportation',
            'utilities': 'Utilities',
            'healthcare': 'Healthcare',
            'entertainment': 'Entertainment'
        }

        for key, cat_name in categories.items():
            if key in question_lower:
                df = self.db.get_invoices_by_category(cat_name)
                total = df['amount'].sum() if not df.empty else 0
                count = len(df)
                return f"You've spent **${total:,.2f}** on {cat_name} across {count} invoice(s)."

        category_breakdown = self.analyzer.get_category_breakdown()

        if category_breakdown.empty:
            return "No spending data available for categories."

        response = "**Spending by Category:**\n\n"
        for _, row in category_breakdown.iterrows():
            response += f"- {row['category']}: ${row['total']:,.2f} ({int(row['count'])} invoices)\n"

        return response

    def handle_prediction_query(self, question):
        result = self.predictor.predict_next_month()
        return result['message']

    def handle_summary_query(self, question):
        return self.analyzer.generate_spending_summary()

    def handle_top_expenses_query(self, question):
        df = self.db.get_all_invoices()

        if df.empty:
            return "No expenses recorded yet."

        top_expenses = df.nlargest(5, 'amount')[['vendor_name', 'amount', 'category', 'invoice_date']]

        response = "**Your Top 5 Expenses:**\n\n"
        for idx, row in top_expenses.iterrows():
            response += f"- **${row['amount']:,.2f}** at {row['vendor_name']} ({row['category']}) on {row['invoice_date']}\n"

        return response

    def answer_with_llm(self, question):
        df = self.db.get_all_invoices()

        if df.empty:
            context = "No invoices have been uploaded yet."
        else:
            total_spending = df['amount'].sum()
            invoice_count = len(df)
            categories = self.analyzer.get_category_breakdown()
            monthly_trend = self.analyzer.get_spending_trend(3)

            context = f"""
User's financial data:
- Total invoices: {invoice_count}
- Total spending: ${total_spending:,.2f}
- Categories: {categories.to_dict('records') if not categories.empty else 'None'}
- Recent monthly spending: {monthly_trend.to_dict('records') if not monthly_trend.empty else 'None'}
"""

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful financial assistant. Answer questions about the user's spending based on the provided data. Be concise and clear."},
                    {"role": "user", "content": f"{context}\n\nQuestion: {question}"}
                ],
                max_tokens=300,
                temperature=0.7
            )

            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Unable to process your question with AI. Error: {str(e)}"

    def answer_question(self, question):
        intent = self.understand_query(question)

        if intent == 'total_spending':
            return self.handle_total_spending_query(question)
        elif intent == 'category':
            return self.handle_category_query(question)
        elif intent == 'prediction':
            return self.handle_prediction_query(question)
        elif intent == 'summary':
            return self.handle_summary_query(question)
        elif intent == 'top_expenses':
            return self.handle_top_expenses_query(question)
        else:
            if self.use_llm:
                return self.answer_with_llm(question)
            else:
                return "I'm not sure how to answer that. Try asking about your total spending, categories, or predictions."
