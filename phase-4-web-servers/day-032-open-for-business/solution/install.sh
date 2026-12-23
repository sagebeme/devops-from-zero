#!/usr/bin/env bash
# Put /work/duka.conf in place as the site "duka", turn it on, check it, and make Nginx run now and at every start-up.
# If the check fails, stop before touching the running Nginx.
set -euo pipefail
sudo install -m 644 /work/duka.conf /etc/nginx/sites-available/duka
sudo ln -sf /etc/nginx/sites-available/duka /etc/nginx/sites-enabled/duka
sudo nginx -t
sudo systemctl enable --now nginx
sudo systemctl reload nginx
