# 🧪 Test Data Guide

How to create and use test invoices for the Invoice Assistant.

## 🎯 Quick Test Data

### Method 1: Use the Sample Invoice Generator (Recommended)

Run the provided script to generate a test invoice:

```bash
python create_sample_invoice.py
```

This creates `sample_invoices/coffee_shop_invoice.png` - a realistic coffee shop receipt!

Then:
1. Start the app: `streamlit run app.py`
2. Go to "Upload Invoice" tab
3. Upload `sample_invoices/coffee_shop_invoice.png`
4. Click "Process Invoice"

### Method 2: Create Text-Based Test Invoices

Create a file called `restaurant_receipt.txt`:

```
BELLA ITALIA RESTAURANT
456 Park Avenue, New York, NY

Date: 02/14/2024
Invoice #12345

Spaghetti Carbonara    $18.00
Caesar Salad           $12.00
Tiramisu              $8.00
Red Wine (Glass)       $10.00

Subtotal              $48.00
Tax                    $4.32
Tip                    $9.60

TOTAL                 $61.92

Thank you for dining with us!
```

Save as PDF or take a screenshot and upload!

### Method 3: Use Real Receipts

The best way to test:

1. Take photos of actual receipts with your phone
2. Transfer to your computer
3. Upload through the app

## 📊 Diverse Test Data

For comprehensive testing, create invoices from different categories:

### Food & Dining
```
STARBUCKS COFFEE
Date: 01/20/2024

Venti Latte           $5.95
Breakfast Sandwich    $6.45
Total                $12.40
```

### Shopping
```
TARGET STORE #1234
Date: 01/18/2024

Toothpaste            $4.99
Shampoo               $8.99
Paper Towels         $12.99
Laundry Detergent    $15.99

Total                $42.96
```

### Transportation
```
UBER RECEIPT
Date: 01/15/2024

Trip from Home to Downtown
Duration: 15 min
Distance: 5.2 miles

Fare                 $12.50
Service Fee           $2.50
Total                $15.00
```

### Utilities
```
CITY ELECTRIC COMPANY
Account #: 123456789
Date: 01/01/2024

Electric Usage (Jan)
650 kWh @ $0.12/kWh

Total Due            $78.00
```

### Healthcare
```
CITY PHARMACY
Date: 01/10/2024

Prescription #1      $15.00
Prescription #2      $28.50
Vitamins             $12.99

Total                $56.49
```

### Entertainment
```
CINEMA MULTIPLEX
Date: 01/22/2024

Movie Tickets (2x)   $30.00
Popcorn (Large)      $8.50
Soda (2x)            $10.00

Total                $48.50
```

## 🎨 Creating Visual Invoices

### Using Google Docs/Word

1. Create a new document
2. Type invoice details (see templates above)
3. Format nicely with bold headers
4. Save as PDF or export as image

### Using Online Invoice Generators

Free tools to create realistic invoices:
- InvoiceGenerator.com
- Invoice-Generator.com
- Wave Invoice Generator
- Zoho Invoice

Create invoices, download as PDF, then upload to test!

### Using Image Editors

1. Open Paint, GIMP, or Photoshop
2. Create white canvas (800x1000 pixels)
3. Add text with invoice details
4. Save as PNG or JPEG

## 📁 Organizing Test Data

Recommended folder structure:

```
sample_invoices/
├── food/
│   ├── restaurant1.pdf
│   ├── coffee_shop.png
│   └── grocery.jpg
├── shopping/
│   ├── target.pdf
│   └── amazon.png
├── transportation/
│   ├── uber1.pdf
│   └── gas_station.jpg
└── utilities/
    ├── electric.pdf
    └── internet.pdf
```

## 🧪 Test Scenarios

### Scenario 1: Basic Functionality Test

Upload 1 invoice from each category:
- 1 Food invoice
- 1 Shopping invoice
- 1 Transportation invoice

Then test:
- View analytics
- Ask chat questions
- Check predictions

### Scenario 2: Monthly Trend Test

Upload 10+ invoices spread across 3 months:
- Month 1: 3 invoices
- Month 2: 4 invoices
- Month 3: 5 invoices

Test monthly trend charts and predictions.

### Scenario 3: Category Analysis Test

Upload 15 invoices:
- 5 Food invoices
- 3 Shopping invoices
- 3 Transportation invoices
- 2 Utilities invoices
- 2 Other invoices

Test category breakdown and insights.

## 💡 Tips for Realistic Testing

### Amounts
- Use realistic amounts ($5-$100 for most categories)
- Include cents (.99, .50, etc.)
- Vary amounts (don't use same values)

### Dates
- Spread dates across multiple months
- Use recent dates (last 3-6 months)
- Include different days of the week

### Vendors
- Use different vendors for same category
- Mix chains and local businesses
- Include vendor addresses (optional)

## 🔍 What to Test

### OCR Accuracy
- Clear, well-lit photos should extract correctly
- Test with different fonts and layouts
- Try rotated images (OCR should still work)

### Data Extraction
- Verify amounts are correct
- Check dates are parsed properly
- Confirm vendors are identified
- Review category assignments

### Analytics
- Totals should match manually calculated sums
- Charts should reflect uploaded data
- Trends should make sense

### Chat Assistant
- Test all sample questions
- Try variations of questions
- Verify answers match actual data

### Predictions
- Need 3+ months of data for good predictions
- Compare predictions to historical averages
- Check confidence levels

## 📋 Sample Test Checklist

After uploading test invoices:

- [ ] All invoices appear in "All Invoices" tab
- [ ] Total spending matches expected sum
- [ ] Categories are assigned correctly
- [ ] Dates are parsed correctly
- [ ] Vendors are identified
- [ ] Charts display properly
- [ ] Chat answers questions accurately
- [ ] Predictions are generated (with 2+ months data)
- [ ] Filters work in "All Invoices" tab
- [ ] Spending summary makes sense

## 🚀 Quick Start Test

For immediate testing:

```bash
# 1. Generate sample invoice
python create_sample_invoice.py

# 2. Start the app
streamlit run app.py

# 3. Upload sample_invoices/coffee_shop_invoice.png

# 4. Ask in chat: "How much did I spend this month?"
```

## 📝 Manual Invoice Template

Copy this template to create quick test invoices:

```
[VENDOR NAME]
[Address]

Date: [MM/DD/YYYY]
Invoice: [NUMBER]

[Item 1]           $[amount]
[Item 2]           $[amount]
[Item 3]           $[amount]

Subtotal          $[amount]
Tax               $[amount]
Total             $[amount]

Thank you!
```

Save as text file, convert to PDF, or screenshot and upload!

---

**With good test data, you can fully explore all features of the Invoice Assistant!**
