
CREATE TABLE customers(
customer_id VARCHAR(50),
customer_city VARCHAR(50),
customer_state VARCHAR(50),
age_group VARCHAR(20),
is_prime_member BOOLEAN
);

CREATE TABLE products(
product_id VARCHAR(50),
product_name TEXT,
category VARCHAR(50),
subcategory VARCHAR(50),
brand VARCHAR(50),
rating FLOAT
);

CREATE TABLE transactions(
transaction_id VARCHAR(50),
customer_id VARCHAR(50),
product_id VARCHAR(50),
order_date DATE,
final_amount_inr FLOAT,
payment_method VARCHAR(50),
delivery_days INT
);
