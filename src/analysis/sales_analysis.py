from pathlib import Path
import pandas as pd
from scipy.stats import ttest_ind

ROOT = Path(__file__).resolve().parents[2]
FACT = ROOT / "data" / "processed" / "fact_sales.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

def load_fact():
    return pd.read_csv(FACT, parse_dates=["order_date"])

def calculate_kpis(df):
    orders = df["order_id"].nunique()
    revenue = df["revenue"].sum()
    profit = df["profit"].sum()
    customers = df["customer_id"].nunique()
    return {
        "total_revenue": round(revenue, 2),
        "total_profit": round(profit, 2),
        "profit_margin": round((profit / revenue * 100) if revenue else 0, 2),
        "total_orders": int(orders),
        "total_customers": int(customers),
        "total_units": int(df["quantity"].sum()),
        "average_order_value": round(revenue / orders, 2) if orders else 0
    }

def monthly_sales(df):
    result = (df.groupby("month", as_index=False)
                .agg(revenue=("revenue","sum"),
                     profit=("profit","sum"),
                     orders=("order_id","nunique"))
                .sort_values("month"))
    return result

def top_products(df, n=10):
    return (df.groupby(["product_id","product_name"], as_index=False)
              .agg(revenue=("revenue","sum"),
                   profit=("profit","sum"),
                   units=("quantity","sum"))
              .sort_values("revenue", ascending=False)
              .head(n))

def rfm_analysis(df):
    reference_date = df["order_date"].max() + pd.Timedelta(days=1)
    rfm = df.groupby("customer_id").agg(
        recency=("order_date", lambda x: (reference_date - x.max()).days),
        frequency=("order_id", "nunique"),
        monetary=("revenue", "sum")
    ).reset_index()

    rfm["R"] = pd.qcut(rfm["recency"].rank(method="first"), 4, labels=[4,3,2,1]).astype(int)
    rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), 4, labels=[1,2,3,4]).astype(int)
    rfm["M"] = pd.qcut(rfm["monetary"].rank(method="first"), 4, labels=[1,2,3,4]).astype(int)
    rfm["rfm_score"] = rfm[["R","F","M"]].sum(axis=1)

    def segment(row):
        if row["rfm_score"] >= 10:
            return "VIP"
        if row["R"] >= 3 and row["F"] >= 3:
            return "Loyal"
        if row["R"] <= 2:
            return "At Risk"
        return "Potential"

    rfm["segment"] = rfm.apply(segment, axis=1)
    return rfm

def gender_ttest(df):
    grouped = df.groupby(["order_id","gender"], as_index=False)["revenue"].sum()
    male = grouped.loc[grouped.gender == "Male", "revenue"]
    female = grouped.loc[grouped.gender == "Female", "revenue"]
    stat, p = ttest_ind(male, female, equal_var=False)
    return {"statistic": float(stat), "p_value": float(p), "significant_at_0_05": bool(p < 0.05)}

if __name__ == "__main__":
    df = load_fact()
    print("KPIs:", calculate_kpis(df))
    monthly_sales(df).to_csv(REPORTS / "monthly_sales.csv", index=False)
    top_products(df).to_csv(REPORTS / "top_products.csv", index=False)
    rfm_analysis(df).to_csv(REPORTS / "rfm_customers.csv", index=False)
    print("Gender t-test:", gender_ttest(df))
