import re
from datetime import datetime
import openai
import os
from dotenv import load_dotenv

load_dotenv()

class InvoiceParser:
    def __init__(self):
        self.categories = [
            "Food & Dining", "Shopping", "Transportation", "Utilities",
            "Healthcare", "Entertainment", "Travel", "Services", "Other"
        ]

        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key:
            openai.api_key = openai_key
            self.use_llm = True
        else:
            self.use_llm = False

    def extract_amount(self, text):
        patterns = [
            r'\$\s*(\d+(?:,\d{3})*(?:\.\d{2})?)',
            r'(?:total|amount|sum|due)[\s:]*\$?\s*(\d+(?:,\d{3})*(?:\.\d{2})?)',
            r'(\d+(?:,\d{3})*\.\d{2})',
        ]

        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                amount_str = matches[-1].replace(',', '')
                try:
                    return float(amount_str)
                except:
                    continue

        return 0.0

    def extract_date(self, text):
        patterns = [
            r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'(\d{4}[/-]\d{1,2}[/-]\d{1,2})',
            r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2},? \d{4})',
        ]

        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                date_str = matches[0]

                for fmt in ['%m/%d/%Y', '%d/%m/%Y', '%Y/%m/%d', '%m-%d-%Y', '%d-%m-%Y', '%Y-%m-%d', '%B %d, %Y', '%b %d, %Y']:
                    try:
                        return datetime.strptime(date_str, fmt).strftime('%Y-%m-%d')
                    except:
                        continue

        return datetime.now().strftime('%Y-%m-%d')

    def extract_vendor(self, text):
        lines = text.split('\n')
        for line in lines[:5]:
            line = line.strip()
            if len(line) > 3 and len(line) < 50:
                if not re.search(r'\d{3,}', line):
                    return line

        return "Unknown Vendor"

    def categorize_simple(self, text, vendor):
        text_lower = (text + " " + vendor).lower()

        food_keywords = ['restaurant', 'cafe', 'food', 'grocery', 'dine', 'pizza', 'burger', 'coffee']
        shopping_keywords = ['store', 'mall', 'shop', 'retail', 'amazon', 'walmart', 'target']
        transport_keywords = ['uber', 'lyft', 'taxi', 'gas', 'fuel', 'parking', 'transit']
        utility_keywords = ['electric', 'water', 'internet', 'phone', 'utility', 'bill']
        healthcare_keywords = ['hospital', 'clinic', 'pharmacy', 'medical', 'doctor', 'health']
        entertainment_keywords = ['movie', 'cinema', 'game', 'sport', 'gym', 'fitness']

        if any(kw in text_lower for kw in food_keywords):
            return "Food & Dining"
        elif any(kw in text_lower for kw in shopping_keywords):
            return "Shopping"
        elif any(kw in text_lower for kw in transport_keywords):
            return "Transportation"
        elif any(kw in text_lower for kw in utility_keywords):
            return "Utilities"
        elif any(kw in text_lower for kw in healthcare_keywords):
            return "Healthcare"
        elif any(kw in text_lower for kw in entertainment_keywords):
            return "Entertainment"
        else:
            return "Other"

    def categorize_with_llm(self, text, vendor):
        try:
            prompt = f"""Analyze this invoice and categorize it into one of these categories:
{', '.join(self.categories)}

Vendor: {vendor}
Invoice text: {text[:500]}

Return ONLY the category name, nothing else."""

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=50,
                temperature=0
            )

            category = response.choices[0].message.content.strip()

            if category in self.categories:
                return category
            else:
                return self.categorize_simple(text, vendor)
        except:
            return self.categorize_simple(text, vendor)

    def parse_invoice(self, text):
        vendor = self.extract_vendor(text)
        amount = self.extract_amount(text)
        invoice_date = self.extract_date(text)

        if self.use_llm:
            category = self.categorize_with_llm(text, vendor)
        else:
            category = self.categorize_simple(text, vendor)

        return {
            'vendor_name': vendor,
            'amount': amount,
            'invoice_date': invoice_date,
            'category': category,
            'raw_text': text
        }
