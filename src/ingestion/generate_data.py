import random
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

random.seed(42)
np.random.seed(42)

cities = {
    "Maharashtra": ["Pune", "Mumbai", "Nagpur"],
    "Karnataka": ["Bengaluru", "Mysuru"],
    "Delhi": ["New Delhi"],
    "Telangana": ["Hyderabad"],
    "Tamil Nadu": ["Chennai", "Coimbatore"],
    "West Bengal": ["Kolkata"],
}
categories = {
    "Electronics": ["Laptop", "Monitor", "Keyboard", "Headphones"],
    "Home": ["Chair", "Desk", "Lamp", "Storage"],
    "Office": ["Printer", "Notebook", "Pen", "Stationery"],
    "Accessories": ["Mouse", "Webcam", "USB Hub", "Backpack"],
}
payment_methods = ["Credit Card", "UPI", "Debit Card", "Net Banking"]
statuses = ["Delivered", "Delivered", "Delivered", "Shipped", "Cancelled", "Returned"]

# Customers
customers = []
for i in range(1, 1001):
    state = random.choice(list(cities))
    city = random.choice(cities[state])
    customers.append({
        "customer_id": f"C{i:05d}",
        "customer_name": f"Customer {i:05d}",
        "gender": random.choice(["Male", "Female", "Other"]),
        "age": int(np.clip(np.random.normal(34, 9), 18, 70)),
        "city": city,
        "state": state,
        "registration_date": (datetime(2024, 1, 1) + timedelta(days=random.randint(0, 900))).date(),
        "customer_segment": random.choice(["Consumer", "Corporate", "Small Business"])
    })
pd.DataFrame(customers).to_csv(RAW / "customers.csv", index=False)

# Suppliers
suppliers = []
for i in range(1, 51):
    suppliers.append({
        "supplier_id": f"S{i:04d}",
        "supplier_name": f"Supplier {i:04d}",
        "supplier_city": random.choice(["Pune","Mumbai","Bengaluru","Delhi","Hyderabad","Chennai"]),
        "supplier_rating": round(random.uniform(2.5, 5.0), 2)
    })
pd.DataFrame(suppliers).to_csv(RAW / "suppliers.csv", index=False)

# Products
products = []
pid = 1
for category, names in categories.items():
    for name in names:
        for variant in range(1, 16):
            cost = round(random.uniform(100, 30000), 2)
            price = round(cost * random.uniform(1.15, 1.65), 2)
            products.append({
                "product_id": f"P{pid:05d}",
                "product_name": f"{name} {variant}",
                "category": category,
                "subcategory": name,
                "cost_price": cost,
                "selling_price": price,
                "supplier_id": random.choice([f"S{x:04d}" for x in range(1,51)])
            })
            pid += 1
pd.DataFrame(products).to_csv(RAW / "products.csv", index=False)

# Orders + items
order_rows = []
item_rows = []
start = datetime(2025, 1, 1)
for i in range(1, 10001):
    customer = random.choice(customers)
    order_date = start + timedelta(days=random.randint(0, 364))
    status = random.choice(statuses)
    order_id = f"O{i:07d}"
    order_rows.append({
        "order_id": order_id,
        "customer_id": customer["customer_id"],
        "order_date": order_date.strftime("%Y-%m-%d"),
        "order_status": status,
        "payment_method": random.choice(payment_methods),
        "shipping_city": customer["city"],
        "shipping_state": customer["state"],
        "delivery_days": random.randint(1, 10) if status not in ["Cancelled"] else None
    })
    for _ in range(random.randint(1, 4)):
        product = random.choice(products)
        qty = random.randint(1, 5)
        discount = round(random.choice([0, 0.05, 0.10, 0.15, 0.20]), 2)
        item_rows.append({
            "order_id": order_id,
            "product_id": product["product_id"],
            "quantity": qty,
            "discount": discount,
            "unit_price": product["selling_price"]
        })

orders = pd.DataFrame(order_rows)
items = pd.DataFrame(item_rows)

# Deliberately inject a few quality issues for practice.
orders.loc[10, "shipping_city"] = None
orders.loc[20, "order_status"] = " delivered "
orders = pd.concat([orders, orders.iloc[[30]]], ignore_index=True)
items.loc[5, "quantity"] = -1

orders.to_csv(RAW / "orders.csv", index=False)
items.to_csv(RAW / "order_items.csv", index=False)

print(f"Generated raw data in {RAW}")
