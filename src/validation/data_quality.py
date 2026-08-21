import pandas as pd

def validate_dataset(name, df, required_columns):
    errors = []
    missing_columns = [c for c in required_columns if c not in df.columns]
    if missing_columns:
        errors.append(f"Missing columns: {missing_columns}")
    if df.empty:
        errors.append("Dataset is empty")
    null_counts = int(df[required_columns].isnull().sum().sum()) if not missing_columns else 0
    return {
        "dataset": name,
        "rows": len(df),
        "null_values": null_counts,
        "duplicate_rows": int(df.duplicated().sum()),
        "errors": errors,
        "status": "FAILED" if errors else "PASSED"
    }

def build_quality_report(data):
    specs = {
        "customers": ["customer_id","customer_name","age"],
        "products": ["product_id","category","cost_price","selling_price"],
        "suppliers": ["supplier_id","supplier_name","supplier_rating"],
        "orders": ["order_id","customer_id","order_date","order_status"],
        "order_items": ["order_id","product_id","quantity","unit_price"],
    }
    return pd.DataFrame([
        validate_dataset(name, data[name], cols)
        for name, cols in specs.items()
    ])
