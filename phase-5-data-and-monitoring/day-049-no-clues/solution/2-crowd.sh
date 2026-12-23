#!/usr/bin/env bash
# Put 2-crowd.conf in place as a drop-in for Nginx (the last one in the alphabet wins) and restart it.
set -euo pipefail
sudo install -D -m 644 /work/2-crowd.conf /etc/systemd/system/nginx.service.d/limits.conf
sudo systemctl daemon-reload
sudo systemctl restart nginx
