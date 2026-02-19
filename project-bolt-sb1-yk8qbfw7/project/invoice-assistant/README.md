# 📊 Intelligent Invoice Assistant

A LOCAL intelligent invoice assistant that runs on your laptop. Upload invoices, extract data automatically, and chat with an AI assistant to understand your spending patterns and predict future expenses.

## 🎯 Features

- **📤 Invoice Upload**: Upload PDF or image invoices through a simple web interface
- **🤖 Smart OCR**: Automatically extract vendor name, amount, date, and category using PaddleOCR
- **💾 Local Storage**: All data stored locally in SQLite database
- **💬 AI Chat Assistant**: Ask natural language questions about your spending
- **📈 Spending Analytics**: Visualize spending patterns with charts and graphs
- **🔮 Expense Prediction**: Forecast next month's expenses using linear regression
- **📊 Category Breakdown**: Automatic categorization of expenses

## 🛠️ Tech Stack

- **Frontend**: Streamlit (single-page app)
- **Backend**: Python
- **Database**: SQLite (local)
- **OCR**: PaddleOCR
- **LLM**: OpenAI API (optional)
- **Analytics**: Pandas, Scikit-learn
- **Charts**: Streamlit built-in charts

## 📁 Project Structure

```
invoice-assistant/
│
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
│
├── database/
│   ├── schema.sql            # Database schema
│   └── db_manager.py         # Database operations
│
├── ocr/
│   ├── ocr_processor.py      # OCR processing with PaddleOCR
│   └── invoice_parser.py     # Extract structured data from text
│
├── analytics/
│   ├── spending_analyzer.py  # Spending analysis and insights
│   └── expense_predictor.py  # Future expense prediction
│
├── chat/
│   └── assistant.py          # AI chat assistant logic
│
└── sample_invoices/          # Sample test invoices (add your own)
```

## 🚀 Installation & Setup

### 1. Prerequisites

- Python 3.8 or higher
- pip package manager

### 2. Clone or Download Project

```bash
cd invoice-assistant
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: PaddleOCR will download required models on first run (~100MB).

### 4. Configure Environment (Optional)

If you want to use OpenAI for better categorization and chat responses:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your_api_key_here
```

**Without OpenAI**: The system will work fine using rule-based categorization and simple query matching.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 📖 How to Use

### 1. Upload Invoice

1. Go to **"Upload Invoice"** tab
2. Click "Browse files" and select a PDF or image invoice
3. Click **"Process Invoice"**
4. Review extracted data (edit if needed)
5. Click **"Save to Database"**

### 2. Chat with Assistant

Go to **"Chat Assistant"** tab and ask questions like:

- "How much did I spend this month?"
- "Show my top expenses"
- "What's my spending on food?"
- "Predict next month's expenses"
- "Give me a spending summary"

### 3. View Analytics

Go to **"Analytics"** tab to see:

- Total spending metrics
- Category breakdown chart
- Monthly spending trends
- Top vendors
- Spending summary with insights
- Future expense predictions

### 4. Browse All Invoices

Go to **"All Invoices"** tab to:

- View all uploaded invoices in a table
- Filter by category
- Sort by date or amount
- See total spending for filtered results

## 🗄️ Database Schema

The SQLite database has one main table:

```sql
CREATE TABLE invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vendor_name TEXT NOT NULL,
    amount REAL NOT NULL,
    invoice_date DATE NOT NULL,
    category TEXT NOT NULL,
    raw_text TEXT,
    file_name TEXT,
    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notes TEXT
);
```

## 🔮 How It Works

### Invoice Processing Flow

```
Upload Invoice → OCR (PaddleOCR) → Text Extraction →
Parse Data (vendor, amount, date, category) → Store in SQLite
```

### Chat Assistant Logic

```
User Question → Intent Recognition →
Query Database OR Calculate → Generate Natural Language Response
```

### Expense Prediction

```
Fetch Monthly Historical Data → Linear Regression →
Predict Next Month → Return Forecast with Confidence
```

## 🧪 Testing with Sample Invoices

Create a `sample_invoices` folder and add some test invoices:

1. Restaurant receipts (PDF or images)
2. Shopping receipts
3. Utility bills
4. Any other invoices

Upload them through the UI and start chatting!

## 📊 Categories

The system auto-detects these categories:

- Food & Dining
- Shopping
- Transportation
- Utilities
- Healthcare
- Entertainment
- Travel
- Services
- Other

## 🎓 Learning Points

This project demonstrates:

- **OCR Integration**: Using PaddleOCR for text extraction
- **Data Extraction**: Regex and LLM-based parsing
- **SQLite Operations**: CRUD operations and queries
- **Data Analysis**: Pandas for aggregation and insights
- **Machine Learning**: Linear regression for forecasting
- **NLP**: Intent recognition and query understanding
- **UI Development**: Streamlit for rapid prototyping
- **Modular Architecture**: Clean separation of concerns

## 🔧 Troubleshooting

### PaddleOCR Installation Issues

If you encounter issues with PaddleOCR:

```bash
pip install paddlepaddle==2.6.0 -i https://mirror.baidu.com/pypi/simple
pip install paddleocr==2.7.3
```

### PDF Processing Issues

Install poppler for PDF support:

- **macOS**: `brew install poppler`
- **Ubuntu**: `sudo apt-get install poppler-utils`
- **Windows**: Download from [poppler releases](https://github.com/oschwartz10612/poppler-windows/releases)

### Database Locked Error

If you get "database is locked" error, close any other connections to the database file.

## 🚀 Future Enhancements

- [ ] Multi-currency support
- [ ] Receipt scanning from mobile
- [ ] Budget tracking and alerts
- [ ] Export data to CSV/Excel
- [ ] Recurring expense detection
- [ ] Tax category mapping
- [ ] Cloud sync option (optional)
- [ ] Multi-user support

## 📝 License

This project is open source and available for educational and personal use.

## 🤝 Contributing

Feel free to fork, modify, and improve this project! It's designed to be a learning resource.

## 📧 Support

For issues or questions, please refer to the code comments or modify as needed for your use case.

---

**Built with ❤️ for learning and portfolio demonstration**
