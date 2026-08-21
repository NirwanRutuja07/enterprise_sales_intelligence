import pandas as pd
from src.analysis.sales_analysis import calculate_kpis

def test_kpis():
    df = pd.DataFrame({
        "order_id": ["O1", "O1", "O2"],
        "customer_id": ["C1", "C1", "C2"],
        "revenue": [100, 50, 200],
        "profit": [20, 10, 40],
        "quantity": [1, 2, 3]
    })
    k = calculate_kpis(df)
    assert k["total_revenue"] == 350
    assert k["total_profit"] == 70
    assert k["total_orders"] == 2
    assert k["total_customers"] == 2
    assert k["total_units"] == 6
    assert k["average_order_value"] == 175
