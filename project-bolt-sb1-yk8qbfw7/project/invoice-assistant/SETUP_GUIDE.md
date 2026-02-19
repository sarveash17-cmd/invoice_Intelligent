# 🚀 Step-by-Step Setup Guide

This guide will walk you through setting up and running the Intelligent Invoice Assistant on your local machine.

## ✅ Prerequisites Checklist

Before starting, make sure you have:

- [ ] Python 3.8 or higher installed
- [ ] pip package manager
- [ ] At least 500MB of free disk space (for dependencies and models)
- [ ] Internet connection (for downloading dependencies)

## 📝 Installation Steps

### Step 1: Verify Python Installation

Open a terminal/command prompt and run:

```bash
python --version
```

or

```bash
python3 --version
```

You should see Python 3.8 or higher. If not, download from [python.org](https://www.python.org/downloads/)

### Step 2: Navigate to Project Directory

```bash
cd invoice-assistant
```

### Step 3: Create Virtual Environment (Recommended)

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will take 5-10 minutes as it downloads:
- Streamlit (web framework)
- PaddleOCR (OCR engine)
- PaddlePaddle (deep learning framework)
- Pandas (data analysis)
- Scikit-learn (machine learning)
- Other dependencies

**Note**: PaddleOCR will download OCR models (~100MB) on first run.

### Step 5: Install Poppler (for PDF support)

**macOS:**
```bash
brew install poppler
```

**Ubuntu/Debian:**
```bash
sudo apt-get install poppler-utils
```

**Windows:**
1. Download from [poppler releases](https://github.com/oschwartz10612/poppler-windows/releases)
2. Extract to `C:\Program Files\poppler`
3. Add `C:\Program Files\poppler\Library\bin` to your PATH

### Step 6: Configure OpenAI API (Optional)

If you want enhanced AI features:

1. Get an API key from [OpenAI](https://platform.openai.com/api-keys)
2. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
3. Edit `.env` and add your key:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

**Without OpenAI**: The app works fine with rule-based logic!

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will:
1. Initialize the SQLite database
2. Start the Streamlit server
3. Open your browser automatically at `http://localhost:8501`

If it doesn't open automatically, manually visit `http://localhost:8501`

## 🎯 First Use Tutorial

### Test the System

1. **Upload a Test Invoice**
   - Go to "Upload Invoice" tab
   - Create a simple test invoice (or use a real one)
   - Click "Browse files" and select it
   - Click "Process Invoice"
   - Review the extracted data
   - Click "Save to Database"

2. **Try the Chat Assistant**
   - Go to "Chat Assistant" tab
   - Type: "How much did I spend this month?"
   - Press Enter
   - See the AI response!

3. **View Analytics**
   - Go to "Analytics" tab
   - See your spending charts and insights
   - Check the expense prediction

4. **Browse Your Data**
   - Go to "All Invoices" tab
   - Filter and sort your invoices
   - View totals

## 🧪 Creating Test Invoices

Don't have real invoices? Create test data:

### Method 1: Use Word/Google Docs

Create a simple document:

```
RESTAURANT ABC
123 Main Street

Date: 2024-01-15
Invoice #: 001

Food & Beverages    $45.00
Tax                  $4.50
Total               $49.50

Thank you!
```

Save as PDF and upload!

### Method 2: Screenshot Actual Receipts

Take a photo of any receipt with your phone and upload it.

### Method 3: Use Online Invoice Generators

Many free invoice generators exist online. Create a few sample invoices and download them.

## 🔧 Troubleshooting

### Issue: "PaddleOCR not found"

**Solution:**
```bash
pip uninstall paddleocr paddlepaddle
pip install paddlepaddle==2.6.0
pip install paddleocr==2.7.3
```

### Issue: "PDF processing failed"

**Solution:** Make sure poppler is installed (see Step 5)

### Issue: "Database locked"

**Solution:**
- Close the app
- Delete `invoice_data.db` file
- Restart the app

### Issue: Port 8501 already in use

**Solution:**
```bash
streamlit run app.py --server.port 8502
```

### Issue: OCR accuracy is poor

**Solutions:**
- Use higher quality images
- Ensure good lighting
- Make sure text is clear and readable
- Try scanning at 300 DPI or higher

### Issue: Slow OCR processing

**Expected**: First run takes longer as models are downloaded
- Subsequent runs are faster
- PDF processing is slower than images
- Multi-page PDFs take longer

## 💡 Tips for Best Results

### Invoice Upload Tips

1. **Image Quality**: Use clear, well-lit photos
2. **File Format**: JPEG and PNG work best
3. **Size**: Keep images under 5MB for faster processing
4. **Orientation**: Make sure text is right-side up

### Chat Assistant Tips

1. **Be Specific**: "How much did I spend on food this month?" is better than "food?"
2. **Use Keywords**: Include words like "total", "category", "predict", "summary"
3. **Ask One Thing**: One question at a time works best

### Analytics Tips

1. **Upload More Data**: More invoices = better predictions
2. **Regular Updates**: Upload invoices regularly for accurate trends
3. **Categorize Correctly**: Review and fix categories if needed

## 🎓 Next Steps

Once everything is working:

1. **Upload Real Invoices**: Start with 5-10 real invoices
2. **Explore Chat**: Try different questions
3. **Review Analytics**: Check your spending patterns
4. **Customize Categories**: Edit `invoice_parser.py` to add your own categories
5. **Modify UI**: Customize `app.py` to match your preferences

## 📊 Understanding the Code

Want to modify the system? Here's what each file does:

- `app.py`: Main UI and page layout
- `database/db_manager.py`: All database operations
- `ocr/ocr_processor.py`: OCR and text extraction
- `ocr/invoice_parser.py`: Data parsing and categorization
- `analytics/spending_analyzer.py`: Spending analysis logic
- `analytics/expense_predictor.py`: Prediction algorithms
- `chat/assistant.py`: Chat and query handling

## 🔒 Privacy Note

All your data stays LOCAL:
- No cloud uploads
- No external services (except optional OpenAI)
- All data in `invoice_data.db` file
- You control everything

## 🆘 Getting Help

If you're stuck:

1. Check error messages carefully
2. Review this guide's troubleshooting section
3. Check Python and package versions
4. Try with a simple test invoice first
5. Review the code comments for insights

## ✨ You're Ready!

You now have a fully functional local invoice assistant. Start uploading invoices and exploring your spending patterns!

---

**Happy Analyzing! 📊💰**
