#!/usr/bin/env bash
# web-01 runs the shop and node_exporter, and has a visitor every half second.
[ "$(hostname)" = web-01 ] || exit 0
systemd-run -q --unit duka -E DUKA_DATA=/tmp/duka.db -E PYTHONDONTWRITEBYTECODE=1 python3 /shop/duka.py
systemctl start prometheus-node-exporter
for _ in $(seq 225); do curl -sf http://localhost:8000/readyz > /dev/null && nc -z localhost 9100 && break; sleep 0.2; done
systemd-run -q --unit visitor bash -c 'while true; do curl -s http://localhost:8000/ > /dev/null; sleep 0.5; done'
