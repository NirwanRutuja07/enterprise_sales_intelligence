import pandas as pd

def clean_customers(df):
    df = df.copy()
    df["customer_name"] = df["customer_name"].astype(str).str.strip()
    df["gender"] = df["gender"].fillna("Unknown").astype(str).str.strip().str.title()
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df["age"] = df["age"].fillna(df["age"].median()).clip(18, 100).astype(int)
    df["registration_date"] = pd.to_datetime(df["registration_date"], errors="coerce")
    return df.drop_duplicates(subset=["customer_id"])

def clean_products(df):
    df = df.copy()
    for col in ["product_name", "category", "subcategory"]:
        df[col] = df[col].astype(str).str.strip().str.title()
    df["cost_price"] = pd.to_numeric(df["cost_price"], errors="coerce")
    df["selling_price"] = pd.to_numeric(df["selling_price"], errors="coerce")
    df = df[(df["cost_price"] >= 0) & (df["selling_price"] >= 0)]
    return df.drop_duplicates(subset=["product_id"])

def clean_suppliers(df):
    df = df.copy()
    df["supplier_name"] = df["supplier_name"].astype(str).str.strip()
    df["supplier_rating"] = pd.to_numeric(df["supplier_rating"], errors="coerce").clip(0, 5)
    return df.drop_duplicates(subset=["supplier_id"])

def clean_orders(df):
    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["order_status"] = df["order_status"].astype(str).str.strip().str.title()
    df["shipping_city"] = df["shipping_city"].fillna("Unknown").astype(str).str.strip().str.title()
    df["shipping_state"] = df["shipping_state"].fillna("Unknown").astype(str).str.strip().str.title()
    df["delivery_days"] = pd.to_numeric(df["delivery_days"], errors="coerce")
    return df.drop_duplicates(subset=["order_id"])

def clean_order_items(df):
    df = df.copy()
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["discount"] = pd.to_numeric(df["discount"], errors="coerce").fillna(0).clip(0, 1)
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df = df[df["quantity"] > 0]
    df = df[df["unit_price"] >= 0]
    return df.dropna(subset=["order_id", "product_id"])
