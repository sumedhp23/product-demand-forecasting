import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker()

categories = {
    "Industrial Paint": ["Epoxy", "PU"],
    "Commercial Paint": ["Emulsion", "Oil"],
    "Artistic Paint": ["Spray", "Watercolor"],
    "Hardware": ["Brush", "Sandpaper", "Adhesive"]
}

products = []
product_id = 1

for category, subs in categories.items():
    for sub in subs:
        products.append([
            product_id,
            category,
            sub,
            random.randint(100, 3000)
        ])
        product_id += 1

products_df = pd.DataFrame(
    products,
    columns=["product_id", "category", "sub_category", "unit_price"]
)

orders = []
start_date = datetime(2023, 1, 1)

for _ in range(15000):
    pid = random.choice(products_df["product_id"])
    date = start_date + timedelta(days=random.randint(0, 540))
    qty = random.randint(1, 20)
    orders.append([pid, date.date(), qty])

orders_df = pd.DataFrame(
    orders,
    columns=["product_id", "order_date", "quantity"]
)

products_df.to_csv("data/raw/products.csv", index=False)
orders_df.to_csv("data/raw/orders.csv", index=False)

print("Synthetic dataset created successfully")
