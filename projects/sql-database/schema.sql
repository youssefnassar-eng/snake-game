PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    city TEXT NOT NULL
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL CHECK (price >= 0),
    stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0)
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('pending', 'paid', 'shipped', 'cancelled')),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    PRIMARY KEY (order_id, product_id),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

INSERT INTO customers VALUES
(1, 'Mona Ali', 'mona@example.com', 'Cairo'),
(2, 'Omar Hassan', 'omar@example.com', 'Giza'),
(3, 'Sara Mostafa', 'sara@example.com', 'Alexandria');

INSERT INTO products VALUES
(1, 'Keyboard', 'Accessories', 850, 20),
(2, 'Mouse', 'Accessories', 420, 35),
(3, 'Monitor', 'Displays', 5200, 8),
(4, 'USB-C Hub', 'Accessories', 1100, 14);

INSERT INTO orders VALUES
(1, 1, '2026-10-02', 'shipped'),
(2, 1, '2026-10-11', 'paid'),
(3, 2, '2026-10-15', 'pending'),
(4, 3, '2026-10-19', 'cancelled');

INSERT INTO order_items VALUES
(1, 1, 1, 850), (1, 2, 2, 420),
(2, 3, 1, 5200), (3, 2, 1, 420),
(3, 4, 1, 1100), (4, 1, 1, 850);
