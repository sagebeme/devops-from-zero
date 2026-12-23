#!/usr/bin/env bash
# Make this server a web server. The first argument is the load balancer's address. Safe to run again.
set -euo pipefail
lb=${1:?Usage: setup-web.sh LOAD_BALANCER_ADDRESS}

id duka > /dev/null 2>&1 || sudo useradd --system --no-create-home --shell /usr/sbin/nologin duka
sudo install -D -m 644 /shop/duka.py /srv/duka/app/duka.py
sudo install -D -m 600 /work/duka.env /etc/duka/duka.env
sudo install -m 644 /work/duka.service /etc/systemd/system/duka.service
sudo systemctl daemon-reload
sudo systemctl enable duka
sudo systemctl restart duka

sudo install -m 644 /work/web-nginx.conf /etc/nginx/sites-available/duka
sudo ln -sf /etc/nginx/sites-available/duka /etc/nginx/sites-enabled/duka
sudo nginx -t
sudo systemctl enable --now nginx
sudo systemctl reload nginx

sudo ufw allow 22/tcp
sudo ufw allow from "$lb" to any port 80 proto tcp
sudo ufw default deny incoming
sudo ufw --force enable
