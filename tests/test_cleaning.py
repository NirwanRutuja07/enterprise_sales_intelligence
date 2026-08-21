import pandas as pd
from src.transformation.cleaning import clean_order_items, clean_orders

def test_negative_quantity_is_removed():
    df = pd.DataFrame({
        "order_id": ["O1", "O2"],
        "product_id": ["P1", "P2"],
        "quantity": [2, -1],
        "discount": [0, 0],
        "unit_price": [100, 100]
    })
    result = clean_order_items(df)
    assert len(result) == 1
    assert result.iloc[0]["quantity"] == 2

def test_order_status_is_standardized():
    df = pd.DataFrame({
        "order_id": ["O1"],
        "customer_id": ["C1"],
        "order_date": ["2025-01-01"],
        "order_status": [" delivered "],
        "payment_method": ["UPI"],
        "shipping_city": ["Pune"],
        "shipping_state": ["Maharashtra"],
        "delivery_days": [3]
    })
    result = clean_orders(df)
    assert result.iloc[0]["order_status"] == "Delivered"
