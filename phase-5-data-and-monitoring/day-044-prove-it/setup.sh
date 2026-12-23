#!/usr/bin/env bash
# The shop's database with a few orders.
systemctl start mysql
mysql -e "CREATE DATABASE duka"
mysql duka < /shop/schema.sql
mysql duka -e "INSERT INTO orders (product_id, quantity) VALUES (1, 2), (3, 10), (1, 4), (5, 1)"
