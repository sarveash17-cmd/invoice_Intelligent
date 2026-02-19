import streamlit as st
import os
import tempfile
from pathlib import Path

from database.db_manager import DatabaseManager
from ocr.ocr_processor import OCRProcessor
from ocr.invoice_parser import InvoiceParser
from analytics.spending_analyzer import SpendingAnalyzer
from analytics.expense_predictor import ExpensePredictor
from chat.assistant import ChatAssistant

st.set_page_config(
    page_title="Intelligent Invoice Assistant",
    page_icon="📊",
    layout="wide"
)

@st.cache_resource
def initialize_components():
    db = DatabaseManager("invoice_data.db")
    ocr = OCRProcessor(use_gpu=False)
    parser = InvoiceParser()
    analyzer = SpendingAnalyzer(db)
    predictor = ExpensePredictor(db)
    assistant = ChatAssistant(db, analyzer, predictor)

    return db, ocr, parser, analyzer, predictor, assistant

db, ocr, parser, analyzer, predictor, assistant = initialize_components()

st.title("📊 Intelligent Invoice Assistant")
st.markdown("Upload invoices, analyze spending, and chat with AI about your expenses.")

tabs = st.tabs(["📤 Upload Invoice", "💬 Chat Assistant", "📈 Analytics", "📋 All Invoices"])

with tabs[0]:
    st.header("Upload Invoice")

    uploaded_file = st.file_uploader(
        "Choose an invoice file (PDF or Image)",
        type=['pdf', 'png', 'jpg', 'jpeg', 'bmp']
    )

    if uploaded_file is not None:
        col1, col2 = st.columns([1, 1])

        with col1:
            st.subheader("Uploaded File")

            if uploaded_file.type == "application/pdf":
                st.info(f"PDF file: {uploaded_file.name}")
            else:
                st.image(uploaded_file, caption=uploaded_file.name, use_container_width=True)

        with col2:
            st.subheader("Extracted Information")

            if st.button("Process Invoice", type="primary"):
                with st.spinner("Processing invoice..."):
                    with tempfile.TemporaryDirectory() as temp_dir:
                        temp_file_path = os.path.join(temp_dir, uploaded_file.name)
                        with open(temp_file_path, 'wb') as f:
                            f.write(uploaded_file.getbuffer())

                        try:
                            raw_text = ocr.process_file(temp_file_path)

                            invoice_data = parser.parse_invoice(raw_text)

                            st.success("Invoice processed successfully!")

                            with st.form("invoice_form"):
                                vendor = st.text_input("Vendor Name", value=invoice_data['vendor_name'])
                                amount = st.number_input("Amount ($)", value=float(invoice_data['amount']), min_value=0.0, step=0.01)
                                invoice_date = st.date_input("Invoice Date", value=invoice_data['invoice_date'])
                                category = st.selectbox("Category", options=parser.categories, index=parser.categories.index(invoice_data['category']) if invoice_data['category'] in parser.categories else 0)
                                notes = st.text_area("Notes (Optional)")

                                submit = st.form_submit_button("Save to Database")

                                if submit:
                                    db.insert_invoice(
                                        vendor_name=vendor,
                                        amount=amount,
                                        invoice_date=str(invoice_date),
                                        category=category,
                                        raw_text=raw_text,
                                        file_name=uploaded_file.name,
                                        notes=notes
                                    )
                                    st.success(f"Invoice saved! Vendor: {vendor}, Amount: ${amount:.2f}")
                                    st.rerun()

                        except Exception as e:
                            st.error(f"Error processing invoice: {str(e)}")

with tabs[1]:
    st.header("💬 Chat with Your Financial Assistant")

    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask about your spending..."):
        st.session_state.chat_history.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = assistant.answer_question(prompt)
            st.markdown(response)

        st.session_state.chat_history.append({"role": "assistant", "content": response})

    st.markdown("---")
    st.markdown("**Try asking:**")
    st.markdown("- How much did I spend this month?")
    st.markdown("- Show my top expenses")
    st.markdown("- What's my spending on food?")
    st.markdown("- Predict next month's expenses")
    st.markdown("- Give me a spending summary")

with tabs[2]:
    st.header("📈 Spending Analytics")

    df = db.get_all_invoices()

    if df.empty:
        st.info("No invoices yet. Upload some invoices to see analytics!")
    else:
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            total_spending = df['amount'].sum()
            st.metric("Total Spending", f"${total_spending:,.2f}")

        with col2:
            invoice_count = len(df)
            st.metric("Total Invoices", invoice_count)

        with col3:
            avg_invoice = df['amount'].mean()
            st.metric("Avg Invoice", f"${avg_invoice:,.2f}")

        with col4:
            categories_count = df['category'].nunique()
            st.metric("Categories", categories_count)

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Spending by Category")
            category_breakdown = analyzer.get_category_breakdown()
            if not category_breakdown.empty:
                st.bar_chart(category_breakdown.set_index('category')['total'])

        with col2:
            st.subheader("Monthly Spending Trend")
            monthly_trend = analyzer.get_spending_trend(6)
            if not monthly_trend.empty:
                st.line_chart(monthly_trend.set_index('month')['total'])

        st.markdown("---")

        st.subheader("Top Vendors")
        top_vendors = analyzer.get_top_vendors(5)
        if not top_vendors.empty:
            st.dataframe(top_vendors, use_container_width=True)

        st.markdown("---")

        st.subheader("📝 Spending Summary")
        summary = analyzer.generate_spending_summary()
        st.markdown(summary)

        st.markdown("---")

        st.subheader("🔮 Expense Prediction")
        prediction = predictor.predict_next_month()
        st.markdown(prediction['message'])

with tabs[3]:
    st.header("📋 All Invoices")

    df = db.get_all_invoices()

    if df.empty:
        st.info("No invoices found. Upload your first invoice to get started!")
    else:
        col1, col2 = st.columns([2, 1])

        with col1:
            category_filter = st.multiselect(
                "Filter by Category",
                options=df['category'].unique(),
                default=df['category'].unique()
            )

        with col2:
            sort_by = st.selectbox("Sort by", ["Date (Newest)", "Date (Oldest)", "Amount (High to Low)", "Amount (Low to High)"])

        filtered_df = df[df['category'].isin(category_filter)]

        if sort_by == "Date (Newest)":
            filtered_df = filtered_df.sort_values('invoice_date', ascending=False)
        elif sort_by == "Date (Oldest)":
            filtered_df = filtered_df.sort_values('invoice_date', ascending=True)
        elif sort_by == "Amount (High to Low)":
            filtered_df = filtered_df.sort_values('amount', ascending=False)
        else:
            filtered_df = filtered_df.sort_values('amount', ascending=True)

        display_df = filtered_df[['vendor_name', 'amount', 'invoice_date', 'category', 'file_name']].copy()
        display_df['amount'] = display_df['amount'].apply(lambda x: f"${x:,.2f}")

        st.dataframe(display_df, use_container_width=True, height=400)

        st.metric("Filtered Total", f"${filtered_df['amount'].sum():,.2f}")

st.sidebar.title("About")
st.sidebar.info("""
**Intelligent Invoice Assistant**

Features:
- 📤 Upload & process invoices
- 🤖 Auto-extract data with OCR
- 💬 Chat with AI assistant
- 📊 Visualize spending patterns
- 🔮 Predict future expenses

Built with Streamlit, PaddleOCR, and SQLite.
""")

st.sidebar.markdown("---")
st.sidebar.markdown("**Status**")

if os.path.exists("invoice_data.db"):
    st.sidebar.success("✅ Database connected")
else:
    st.sidebar.warning("⚠️ Database not initialized")

if os.getenv("OPENAI_API_KEY"):
    st.sidebar.success("✅ OpenAI API configured")
else:
    st.sidebar.warning("⚠️ OpenAI API not configured (using simple rules)")
