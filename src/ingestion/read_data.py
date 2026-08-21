import pandas as pd
from src.utils import RAW_DIR

def load_raw_data():
    return {
        "customers": pd.read_csv(RAW_DIR / "customers.csv"),
        "products": pd.read_csv(RAW_DIR / "products.csv"),
        "suppliers": pd.read_csv(RAW_DIR / "suppliers.csv"),
        "orders": pd.read_csv(RAW_DIR / "orders.csv"),
        "order_items": pd.read_csv(RAW_DIR / "order_items.csv"),
    }
