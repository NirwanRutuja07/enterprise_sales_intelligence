from pathlib import Path
import pandas as pd
from fastapi import FastAPI, HTTPException

ROOT = Path(__file__).resolve().parents[2]
FACT = ROOT / "data" / "processed" / "fact_sales.csv"

app = FastAPI(
    title="Enterprise Sales Intelligence API",
    version="1.0.0",
    description="Analytics API for sales, customers, products and RFM segments."
)

def get_fact():
    if not FACT.exists():
        raise HTTPException(503, "Run the ETL pipeline first.")
    return pd.read_csv(FACT, parse_dates=["order_date"])

@app.get("/health")
def health():
    return {"status": "healthy", "service": "sales-intelligence-api"}

@app.get("/kpis")
def kpis():
    df = get_fact()
    orders = df["order_id"].nunique()
    revenue = df["revenue"].sum()
    profit = df["profit"].sum()
    return {
        "total_revenue": round(float(revenue), 2),
        "total_profit": round(float(profit), 2),
        "profit_margin_percent": round(float(profit / revenue * 100), 2),
        "orders": int(orders),
        "customers": int(df["customer_id"].nunique()),
        "average_order_value": round(float(revenue / orders), 2)
    }

@app.get("/sales/monthly")
def monthly_sales():
    df = get_fact()
    result = (df.groupby("month", as_index=False)
                .agg(revenue=("revenue","sum"),
                     profit=("profit","sum"),
                     orders=("order_id","nunique")))
    return result.to_dict(orient="records")

@app.get("/products/top")
def top_products(limit: int = 10):
    if not 1 <= limit <= 100:
        raise HTTPException(400, "limit must be between 1 and 100")
    df = get_fact()
    result = (df.groupby(["product_id","product_name"], as_index=False)
                .agg(revenue=("revenue","sum"),
                     profit=("profit","sum"),
                     units=("quantity","sum"))
                .sort_values("revenue", ascending=False)
                .head(limit))
    return result.to_dict(orient="records")

@app.get("/customers/top")
def top_customers(limit: int = 10):
    if not 1 <= limit <= 100:
        raise HTTPException(400, "limit must be between 1 and 100")
    df = get_fact()
    result = (df.groupby("customer_id", as_index=False)
                .agg(revenue=("revenue","sum"),
                     orders=("order_id","nunique"))
                .sort_values("revenue", ascending=False)
                .head(limit))
    return result.to_dict(orient="records")

@app.get("/customers/{customer_id}")
def customer(customer_id: str):
    df = get_fact()
    customer_df = df[df["customer_id"] == customer_id]
    if customer_df.empty:
        raise HTTPException(404, "Customer not found")
    revenue = customer_df["revenue"].sum()
    orders = customer_df["order_id"].nunique()
    return {
        "customer_id": customer_id,
        "total_orders": int(orders),
        "total_spend": round(float(revenue), 2),
        "average_order_value": round(float(revenue / orders), 2)
    }

@app.get("/customers/{customer_id}/orders")
def customer_orders(customer_id: str):
    df = get_fact()
    customer_df = df[df["customer_id"] == customer_id]
    if customer_df.empty:
        raise HTTPException(404, "Customer not found")
    result = (customer_df.groupby("order_id", as_index=False)
              .agg(order_date=("order_date","first"),
                   revenue=("revenue","sum"),
                   profit=("profit","sum"),
                   status=("order_status","first")))
    result["order_date"] = result["order_date"].dt.strftime("%Y-%m-%d")
    return result.to_dict(orient="records")

@app.get("/analytics/rfm")
def rfm():
    from src.analysis.sales_analysis import rfm_analysis
    result = rfm_analysis(get_fact())
    return result.to_dict(orient="records")
