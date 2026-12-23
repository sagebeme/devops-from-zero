-- Kata: Read-Only Rehema. 'rehema'@'localhost', auth_socket, may read duka.products and duka.orders and nothing else.
CREATE USER IF NOT EXISTS 'rehema'@'localhost' IDENTIFIED WITH auth_socket;
GRANT SELECT ON duka.products TO 'rehema'@'localhost';
GRANT SELECT ON duka.orders TO 'rehema'@'localhost';
