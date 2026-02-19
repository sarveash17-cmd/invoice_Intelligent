# ⚡ Quick Start Guide

Get your Invoice Assistant running in 5 minutes!

## 🚀 Super Quick Setup

### 1. Install Python Dependencies

```bash
cd invoice-assistant
pip install -r requirements.txt
```

**Wait 5-10 minutes for installation to complete.**

### 2. Run the Application

```bash
streamlit run app.py
```

**That's it!** The app opens at `http://localhost:8501`

## 🎯 First Steps

### Upload Your First Invoice

1. Click **"Upload Invoice"** tab
2. Choose any PDF or image invoice
3. Click **"Process Invoice"**
4. Review the extracted data
5. Click **"Save to Database"**

### Ask Questions

1. Go to **"Chat Assistant"** tab
2. Type: `How much did I spend this month?`
3. Get instant answers!

### View Analytics

1. Click **"Analytics"** tab
2. See charts and predictions

## 💡 Sample Questions

Try these in the chat:

```
How much did I spend this month?
Show my top expenses
What's my spending on food?
Predict next month's expenses
Give me a spending summary
```

## 🔧 Optional: Enable AI Features

For better responses, add OpenAI API key:

```bash
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=your_key_here
```

Restart the app after adding the key.

## 📋 Quick Troubleshooting

**Problem**: App won't start
- **Fix**: Make sure you're in the `invoice-assistant` folder
- **Fix**: Activate virtual environment if you created one

**Problem**: OCR not working
- **Fix**: First run downloads models (~100MB), be patient
- **Fix**: Check internet connection

**Problem**: PDF won't process
- **Fix**: Install poppler (see SETUP_GUIDE.md)

**Problem**: Port already in use
- **Fix**: Run `streamlit run app.py --server.port 8502`

## 🎓 Learn More

For detailed setup instructions, see:
- `SETUP_GUIDE.md` - Step-by-step installation
- `README.md` - Full documentation

## ✨ You're Ready to Go!

Start uploading invoices and tracking your spending! 🎉

---

**Need help?** Check `SETUP_GUIDE.md` for detailed troubleshooting.
