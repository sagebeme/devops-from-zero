#!/bin/bash
# Runs once, inside MySQL's container: the user duka, who may do what the shop needs and no more.
mysql -uroot -p"$MYSQL_ROOT_PASSWORD" <<SQL
CREATE USER 'duka'@'%' IDENTIFIED BY '$DB_PASSWORD';
GRANT SELECT ON duka.products TO 'duka'@'%';
GRANT SELECT, INSERT ON duka.orders TO 'duka'@'%';
SQL
