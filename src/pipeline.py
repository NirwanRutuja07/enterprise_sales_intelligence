import pandas as pd
from src.utils import PROCESSED_DIR, REPORT_DIR, logger
from src.ingestion.read_data import load_raw_data
from src.transformation.cleaning import (
    clean_customers, clean_products, clean_suppliers,
    clean_orders, clean_order_items
)
from src.transformation.feature_engineering import build_fact_sales
from src.validation.data_quality import build_quality_report

def run():
    logger.info("Pipeline started")
    data = load_raw_data()

    data["customers"] = clean_customers(data["customers"])
    data["products"] = clean_products(data["products"])
    data["suppliers"] = clean_suppliers(data["suppliers"])
    data["orders"] = clean_orders(data["orders"])
    data["order_items"] = clean_order_items(data["order_items"])

    quality = build_quality_report(data)
    quality.to_csv(REPORT_DIR / "data_quality_report.csv", index=False)

    fact = build_fact_sales(
        data["customers"], data["products"],
        data["orders"], data["order_items"]
    )

    for name, df in data.items():
        df.to_csv(PROCESSED_DIR / f"{name}.csv", index=False)

    fact.to_csv(PROCESSED_DIR / "fact_sales.csv", index=False)

    from src.analysis.sales_analysis import calculate_kpis
    pd.DataFrame([calculate_kpis(fact)]).to_csv(
        REPORT_DIR / "kpis.csv", index=False
    )

    logger.info("Pipeline completed successfully")
    print("ETL completed.")
    print(quality.to_string(index=False))
    print("Processed files:", PROCESSED_DIR)
    print("Reports:", REPORT_DIR)

if __name__ == "__main__":
    run()
