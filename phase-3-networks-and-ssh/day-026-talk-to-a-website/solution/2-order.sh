#!/usr/bin/env bash
# Arguments: product id, quantity. Order it and print only the total. If the shop refuses, end with a non-zero code.
set -euo pipefail
curl -s --fail --max-time 5 --json "{\"product_id\": $1, \"quantity\": $2}" http://web-02:8000/api/orders | jq '.total_kes'
