#!/usr/bin/env bash
# Print the names of the products in the category given as the first argument, one per line.
curl -s --fail --max-time 5 "http://web-02:8000/api/products?category=$1" | jq -r '.[].name'
