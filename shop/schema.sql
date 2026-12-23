-- Duka Letu's tables and first products, for MySQL. Safe to run again.
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(80) NOT NULL UNIQUE,
    category VARCHAR(40) NOT NULL,
    price_kes INT NOT NULL
);
CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products (id)
);
INSERT IGNORE INTO products (id, name, category, price_kes) VALUES
    (1, 'Unga 2kg', 'flour', 160),
    (2, 'Sugar 1kg', 'dry', 150),
    (3, 'Milk 500ml', 'dairy', 60),
    (4, 'Yoghurt', 'dairy', 95),
    (5, 'Soap', 'home', 45);
