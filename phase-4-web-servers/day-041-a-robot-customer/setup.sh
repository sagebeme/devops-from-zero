#!/usr/bin/env bash
# The shop, with a few orders in it.
systemd-run -q --unit duka -E DUKA_TOKEN=practice-only -E DUKA_DATA=/tmp/duka.db -E PYTHONDONTWRITEBYTECODE=1 python3 /shop/duka.py
for _ in $(seq 225); do curl -sf http://localhost:8000/readyz > /dev/null && break; sleep 0.2; done
for order in 1:2 3:10 1:4; do
  curl -sf --json "{\"product_id\": ${order%:*}, \"quantity\": ${order#*:}}" http://localhost:8000/api/orders > /dev/null || exit 1
done
