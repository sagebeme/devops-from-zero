#!/usr/bin/env bash
# Make /etc/haproxy/certs/duka.pem (mode 600) from duka.crt and duka.key, check /work/haproxy.cfg, put it in place, start.
set -euo pipefail
sudo bash -c 'umask 077; cd /etc/haproxy/certs && cat duka.crt duka.key > duka.pem'
sudo haproxy -c -f /work/haproxy.cfg
sudo install -m 644 /work/haproxy.cfg /etc/haproxy/haproxy.cfg
sudo systemctl enable haproxy
sudo systemctl restart haproxy
