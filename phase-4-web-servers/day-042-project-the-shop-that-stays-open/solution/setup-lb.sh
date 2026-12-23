#!/usr/bin/env bash
# Make this server the load balancer. Safe to run again.
set -euo pipefail
sudo bash -c 'umask 077; cd /etc/haproxy/certs && cat duka.crt duka.key > duka.pem'
sudo haproxy -c -f /work/haproxy.cfg
sudo install -m 644 /work/haproxy.cfg /etc/haproxy/haproxy.cfg
sudo systemctl enable haproxy
sudo systemctl restart haproxy

sudo ufw allow 22/tcp
sudo ufw allow 80,443/tcp
sudo ufw default deny incoming
sudo ufw --force enable
