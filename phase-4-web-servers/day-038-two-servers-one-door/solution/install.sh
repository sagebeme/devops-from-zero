#!/usr/bin/env bash
# Check /work/haproxy.cfg, and only if it's right put it in place, start HAProxy now and at start-up, and reload it.
set -euo pipefail
haproxy -c -f /work/haproxy.cfg
sudo install -m 644 /work/haproxy.cfg /etc/haproxy/haproxy.cfg
sudo systemctl enable --now haproxy
sudo systemctl reload haproxy
