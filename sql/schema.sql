CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(200),
    gender VARCHAR(20),
    age INTEGER,
    city VARCHAR(100),
    state VARCHAR(100),
    registration_date DATE,
    customer_segment VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS products (
    product_id VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(200),
    category VARCHAR(100),
    subcategory VARCHAR(100),
    cost_price NUMERIC(14,2),
    selling_price NUMERIC(14,2),
    supplier_id VARCHAR(20)
);

CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id VARCHAR(20) PRIMARY KEY,
    supplier_name VARCHAR(200),
    supplier_city VARCHAR(100),
    supplier_rating NUMERIC(3,2)
);

CREATE TABLE IF NOT EXISTS orders (
    order_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20),
    order_date DATE,
    order_status VARCHAR(30),
    payment_method VARCHAR(50),
    shipping_city VARCHAR(100),
    shipping_state VARCHAR(100),
    delivery_days NUMERIC
);

CREATE TABLE IF NOT EXISTS order_items (
    order_id VARCHAR(20),
    product_id VARCHAR(20),
    quantity INTEGER,
    discount NUMERIC(6,4),
    unit_price NUMERIC(14,2)
);

CREATE TABLE IF NOT EXISTS fact_sales (
    order_id VARCHAR(20),
    customer_id VARCHAR(20),
    product_id VARCHAR(20),
    order_date DATE,
    order_status VARCHAR(30),
    category VARCHAR(100),
    product_name VARCHAR(200),
    quantity INTEGER,
    unit_price NUMERIC(14,2),
    discount NUMERIC(6,4),
    revenue NUMERIC(16,2),
    cost NUMERIC(16,2),
    profit NUMERIC(16,2),
    profit_margin NUMERIC(8,4),
    shipping_city VARCHAR(100),
    shipping_state VARCHAR(100),
    payment_method VARCHAR(50),
    delivery_days NUMERIC,
    gender VARCHAR(20),
    age INTEGER,
    customer_segment VARCHAR(50),
    month VARCHAR(7),
    year INTEGER,
    age_group VARCHAR(20)
);

CREATE INDEX IF NOT EXISTS idx_fact_sales_order_date ON fact_sales(order_date);
CREATE INDEX IF NOT EXISTS idx_fact_sales_customer ON fact_sales(customer_id);
CREATE INDEX IF NOT EXISTS idx_fact_sales_product ON fact_sales(product_id);
