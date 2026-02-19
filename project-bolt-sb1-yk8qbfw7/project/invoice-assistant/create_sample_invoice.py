#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

def create_sample_invoice(output_path="sample_invoice.png"):
    width, height = 800, 1000
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)

    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
        header_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        body_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except:
        title_font = ImageFont.load_default()
        header_font = ImageFont.load_default()
        body_font = ImageFont.load_default()

    y_position = 50

    draw.text((width//2 - 150, y_position), "THE COFFEE HOUSE", fill='black', font=title_font)
    y_position += 60

    draw.text((50, y_position), "123 Main Street", fill='gray', font=body_font)
    y_position += 35
    draw.text((50, y_position), "New York, NY 10001", fill='gray', font=body_font)
    y_position += 35
    draw.text((50, y_position), "Tel: (555) 123-4567", fill='gray', font=body_font)
    y_position += 60

    draw.line([(50, y_position), (width-50, y_position)], fill='black', width=2)
    y_position += 30

    draw.text((50, y_position), "Invoice #: 2024-001", fill='black', font=body_font)
    y_position += 35
    draw.text((50, y_position), "Date: January 15, 2024", fill='black', font=body_font)
    y_position += 60

    draw.line([(50, y_position), (width-50, y_position)], fill='black', width=2)
    y_position += 30

    draw.text((50, y_position), "Item", fill='black', font=header_font)
    draw.text((width-200, y_position), "Amount", fill='black', font=header_font)
    y_position += 45

    items = [
        ("Cappuccino (Large)", "$5.50"),
        ("Blueberry Muffin", "$4.25"),
        ("Espresso Shot", "$3.00"),
        ("Croissant", "$4.75"),
    ]

    for item_name, item_price in items:
        draw.text((70, y_position), item_name, fill='black', font=body_font)
        draw.text((width-200, y_position), item_price, fill='black', font=body_font)
        y_position += 35

    y_position += 30
    draw.line([(50, y_position), (width-50, y_position)], fill='gray', width=1)
    y_position += 30

    draw.text((70, y_position), "Subtotal", fill='black', font=body_font)
    draw.text((width-200, y_position), "$17.50", fill='black', font=body_font)
    y_position += 35

    draw.text((70, y_position), "Tax (8%)", fill='black', font=body_font)
    draw.text((width-200, y_position), "$1.40", fill='black', font=body_font)
    y_position += 35

    draw.line([(50, y_position), (width-50, y_position)], fill='black', width=2)
    y_position += 30

    draw.text((50, y_position), "Total", fill='black', font=header_font)
    draw.text((width-200, y_position), "$18.90", fill='black', font=header_font)
    y_position += 60

    draw.line([(50, y_position), (width-50, y_position)], fill='black', width=2)
    y_position += 40

    draw.text((width//2 - 120, y_position), "Thank you for your visit!", fill='gray', font=body_font)
    y_position += 35
    draw.text((width//2 - 180, y_position), "Please visit us again soon!", fill='gray', font=body_font)

    os.makedirs("sample_invoices", exist_ok=True)
    full_path = os.path.join("sample_invoices", output_path)
    img.save(full_path)
    print(f"Sample invoice created: {full_path}")

    return full_path

if __name__ == "__main__":
    print("Creating sample invoice...")
    create_sample_invoice("coffee_shop_invoice.png")

    print("\nYou can now:")
    print("1. Run: streamlit run app.py")
    print("2. Upload the invoice from sample_invoices/coffee_shop_invoice.png")
    print("3. Test the invoice processing!")
