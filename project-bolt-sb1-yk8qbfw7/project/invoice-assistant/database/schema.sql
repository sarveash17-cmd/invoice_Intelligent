-- Invoice Assistant Database Schema

CREATE TABLE IF NOT EXISTS invoices (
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

CREATE INDEX IF NOT EXISTS idx_invoice_date ON invoices(invoice_date);
CREATE INDEX IF NOT EXISTS idx_category ON invoices(category);
CREATE INDEX IF NOT EXISTS idx_vendor ON invoices(vendor_name);
