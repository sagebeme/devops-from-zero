#!/usr/bin/env bash
# db-01 has the shop's data. db-02 has an empty MySQL.
systemctl enable --now mysql 2> /dev/null
[ "$(hostname)" = db-01 ] || exit 0
mysql -e "CREATE DATABASE duka"
mysql duka < /shop/schema.sql
mysql duka -e "INSERT INTO orders (product_id, quantity) VALUES (1, 2), (3, 10)"
