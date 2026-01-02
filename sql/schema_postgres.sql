CREATE TABLE IF NOT EXISTS products (
    product_id SERIAL PRIMARY KEY,
    category VARCHAR(50),
    sub_category VARCHAR(50),
    unit_price FLOAT
);

CREATE TABLE IF NOT EXISTS orders (
    order_id SERIAL PRIMARY KEY,
    product_id INT REFERENCES products(product_id),
    order_date DATE,
    quantity INT
);

CREATE TABLE IF NOT EXISTS inventory (
    product_id INT PRIMARY KEY,
    stock_level INT,
    reorder_level INT
);
