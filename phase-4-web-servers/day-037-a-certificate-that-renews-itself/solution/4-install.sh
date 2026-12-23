#!/usr/bin/env bash
# Set everything up: HTTP first, then the certificate, then HTTPS, the deploy hook (mode 755) and certbot.timer.
set -euo pipefail
sites=/etc/nginx/sites-enabled
sudo install -m 644 /work/0-http.conf "$sites/duka-http"
sudo nginx -t
sudo systemctl enable --now nginx
sudo systemctl reload nginx
bash /work/1-get-cert.sh
sudo install -m 644 /work/2-https.conf "$sites/duka-https"
sudo install -D -m 755 /work/3-reload-nginx.sh /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh
sudo nginx -t
sudo systemctl reload nginx
sudo systemctl enable --now certbot.timer
