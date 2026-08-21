CREATE OR REPLACE VIEW vw_monthly_sales AS
SELECT
    month,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit,
    COUNT(DISTINCT order_id) AS orders,
    COUNT(DISTINCT customer_id) AS customers
FROM fact_sales
GROUP BY month
ORDER BY month;

CREATE OR REPLACE VIEW vw_category_sales AS
SELECT
    category,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit,
    SUM(quantity) AS units
FROM fact_sales
GROUP BY category
ORDER BY revenue DESC;

CREATE OR REPLACE VIEW vw_customer_sales AS
SELECT
    customer_id,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit,
    COUNT(DISTINCT order_id) AS orders
FROM fact_sales
GROUP BY customer_id
ORDER BY revenue DESC;

CREATE OR REPLACE VIEW vw_operations AS
SELECT
    order_status,
    COUNT(DISTINCT order_id) AS orders,
    AVG(delivery_days) AS avg_delivery_days,
    SUM(revenue) AS revenue
FROM fact_sales
GROUP BY order_status;
