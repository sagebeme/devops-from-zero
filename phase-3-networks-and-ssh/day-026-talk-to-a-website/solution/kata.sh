#!/usr/bin/env bash
# Kata: The Dearest Thing. Print the name of the most expensive product.
curl -s --fail --max-time 5 http://web-02:8000/api/products | jq -r 'max_by(.price_kes).name'
