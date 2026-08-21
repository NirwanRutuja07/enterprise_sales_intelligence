# Power BI Guide

## Recommended data sources

For a simple local setup, import:

- `data/processed/fact_sales.csv`
- `data/processed/customers.csv`
- `data/processed/products.csv`
- `data/processed/suppliers.csv`

For a database-driven setup, connect Power BI directly to PostgreSQL and use:

- `vw_monthly_sales`
- `vw_category_sales`
- `vw_customer_sales`
- `vw_operations`

## Suggested measures

```DAX
Total Revenue = SUM(fact_sales[revenue])

Total Profit = SUM(fact_sales[profit])

Total Orders = DISTINCTCOUNT(fact_sales[order_id])

Total Customers = DISTINCTCOUNT(fact_sales[customer_id])

Average Order Value =
DIVIDE([Total Revenue], [Total Orders])

Profit Margin =
DIVIDE([Total Profit], [Total Revenue])
```

## Dashboard pages

### Executive Summary
Cards: Revenue, Profit, Orders, Customers, AOV, Profit Margin.

### Sales Analysis
Monthly revenue, category revenue, regional revenue, top products.

### Customer Analytics
RFM segments, top customers, customer revenue distribution.

### Operations
Order status, cancellation rate, delivery days, regional performance.
