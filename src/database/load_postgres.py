import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")
PROCESSED = ROOT / "data" / "processed"

def get_engine():
    url = (
        f"postgresql+psycopg2://{os.getenv('DB_USER','postgres')}:"
        f"{os.getenv('DB_PASSWORD','postgres')}@"
        f"{os.getenv('DB_HOST','localhost')}:"
        f"{os.getenv('DB_PORT','5432')}/"
        f"{os.getenv('DB_NAME','sales_intelligence')}"
    )
    return create_engine(url)

def load():
    engine = get_engine()
    files = [
        ("customers", "customers.csv"),
        ("products", "products.csv"),
        ("suppliers", "suppliers.csv"),
        ("orders", "orders.csv"),
        ("order_items", "order_items.csv"),
        ("fact_sales", "fact_sales.csv"),
    ]
    for table, filename in files:
        df = pd.read_csv(PROCESSED / filename)
        df.to_sql(table, engine, if_exists="replace", index=False)
        print(f"Loaded {table}: {len(df)} rows")

if __name__ == "__main__":
    load()
