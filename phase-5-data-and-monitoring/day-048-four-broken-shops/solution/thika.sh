#!/usr/bin/env bash
# Repair the shop in Thika, so that it stays repaired after a restart.
# Nginx passed visitors on to port 8080. The shop is on 8000.
set -euo pipefail
sudo sed -i 's/127.0.0.1:8080/127.0.0.1:8000/' /etc/nginx/sites-available/duka
sudo nginx -t
sudo systemctl reload nginx
