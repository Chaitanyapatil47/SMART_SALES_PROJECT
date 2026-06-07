import os
import django
import random
from datetime import timedelta, date
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from inventory.models import Product, Sale
def populate_data():
    print("Clearing old data...")
    Product.objects.all().delete()
    Sale.objects.all().delete()

    # 2. Define enterprise products with different stock scenarios to test your AI
    products_info = [
        {"name": "Wireless Noise-Canceling Headphones", "stock": 45, "reorder": 60}, # Low stock (Will trigger RED)
        {"name": "Smart Home Hub System", "stock": 150, "reorder": 40},              # Healthy stock (Will trigger GREEN)
        {"name": "Mechanical Gaming Keyboard", "stock": 18, "reorder": 30},          # Critical stock (Will trigger RED)
    ]

    print("Generating new products and 60 days of historical sales data...")
    today = date.today()
    for p_data in products_info:
        product = Product.objects.create(
            name=p_data["name"],
            current_stock=p_data["stock"],
            reorder_level=p_data["reorder"]
        )
        print(f" -> Created: {product.name}")

        for i in range(60, 0, -1):
            sale_date = today - timedelta(days=i)
            # Create a randomized daily sales trend 
            base_sales = random.randint(5, 25) 
            Sale.objects.create(product=product, date=sale_date, quantity_sold=base_sales)
    print("\n Success! Database is fully loaded. You can now use the dashboard.")

if __name__ == '__main__':
    populate_data()