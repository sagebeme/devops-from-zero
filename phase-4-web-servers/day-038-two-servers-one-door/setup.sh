#!/usr/bin/env bash
# The web servers run the shop on port 8000.
[ "$(hostname)" = lb-01 ] && exit 0
systemd-run -q --unit duka -E DUKA_DATA=/tmp/duka.db -E PYTHONDONTWRITEBYTECODE=1 python3 /shop/duka.py
for _ in $(seq 225); do curl -sf http://localhost:8000/readyz > /dev/null && exit 0; sleep 0.2; done
exit 1
