CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    category VARCHAR(50),
    sub_category VARCHAR(50),
    unit_price FLOAT
);

CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    product_id INT,
    order_date DATE,
    quantity INT
);

CREATE TABLE inventory (
    product_id INT,
    stock_level INT,
    reorder_level INT
);
