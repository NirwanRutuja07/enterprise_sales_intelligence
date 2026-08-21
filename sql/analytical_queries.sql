-- 1. Top 10 products by revenue
SELECT product_id, product_name, SUM(revenue) AS revenue
FROM fact_sales
GROUP BY product_id, product_name
ORDER BY revenue DESC
LIMIT 10;

-- 2. Monthly revenue and month-over-month growth
WITH monthly AS (
    SELECT month, SUM(revenue) AS revenue
    FROM fact_sales
    GROUP BY month
)
SELECT
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month) AS previous_month,
    ROUND(
        100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
        / NULLIF(LAG(revenue) OVER (ORDER BY month), 0), 2
    ) AS mom_growth_pct
FROM monthly
ORDER BY month;

-- 3. Top customers
SELECT
    customer_id,
    SUM(revenue) AS revenue,
    COUNT(DISTINCT order_id) AS orders,
    RANK() OVER (ORDER BY SUM(revenue) DESC) AS customer_rank
FROM fact_sales
GROUP BY customer_id
ORDER BY customer_rank
LIMIT 20;

-- 4. Category contribution
SELECT
    category,
    SUM(revenue) AS revenue,
    ROUND(
        100.0 * SUM(revenue) / SUM(SUM(revenue)) OVER (), 2
    ) AS revenue_share_pct
FROM fact_sales
GROUP BY category
ORDER BY revenue DESC;

-- 5. Cancellation rate
SELECT
    ROUND(
        100.0 * COUNT(DISTINCT CASE WHEN order_status = 'Cancelled'
                                    THEN order_id END)
        / NULLIF(COUNT(DISTINCT order_id), 0), 2
    ) AS cancellation_rate_pct
FROM fact_sales;

-- 6. Customers with more than one order
SELECT customer_id, COUNT(DISTINCT order_id) AS orders
FROM fact_sales
GROUP BY customer_id
HAVING COUNT(DISTINCT order_id) > 1;

-- 7. Regional performance
SELECT
    shipping_state,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit,
    COUNT(DISTINCT order_id) AS orders
FROM fact_sales
GROUP BY shipping_state
ORDER BY revenue DESC;
