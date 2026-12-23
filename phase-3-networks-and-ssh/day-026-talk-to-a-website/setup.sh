#!/usr/bin/env bash
# web-02 runs the shop. The token is only for this practice server.
[ "$(hostname)" = web-02 ] || exit 0
systemd-run -q --unit duka -E DUKA_TOKEN=practice-only -E DUKA_DATA=/tmp/duka.db -E PYTHONDONTWRITEBYTECODE=1 python3 /shop/duka.py
for _ in $(seq 225); do curl -sf http://localhost:8000/readyz > /dev/null && exit 0; sleep 0.2; done
exit 1
