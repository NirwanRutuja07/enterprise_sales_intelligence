import pandas as pd

def build_fact_sales(customers, products, orders, items):
    df = (
        items.merge(orders, on="order_id", how="inner")
             .merge(products, on="product_id", how="inner")
             .merge(customers[["customer_id", "gender", "age", "customer_segment"]],
                    on="customer_id", how="left")
    )
    df["gross_amount"] = df["quantity"] * df["unit_price"]
    df["discount_amount"] = df["gross_amount"] * df["discount"]
    df["revenue"] = df["gross_amount"] - df["discount_amount"]
    df["cost"] = df["quantity"] * df["cost_price"]
    df["profit"] = df["revenue"] - df["cost"]
    df["profit_margin"] = df["profit"].div(df["revenue"].replace(0, pd.NA))
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    df["year"] = df["order_date"].dt.year
    df["age_group"] = pd.cut(
        df["age"], bins=[0,25,35,50,200],
        labels=["18-25","26-35","36-50","50+"]
    )
    return df
