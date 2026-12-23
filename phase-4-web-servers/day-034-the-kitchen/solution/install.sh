#!/usr/bin/env bash
# Install the app, its settings and its service, and start it now and at every start-up. Safe to run again.
set -euo pipefail
id duka > /dev/null 2>&1 || sudo useradd --system --no-create-home --shell /usr/sbin/nologin duka
sudo install -D -m 644 /shop/duka.py /srv/duka/app/duka.py
sudo install -D -m 600 /work/duka.env /etc/duka/duka.env
sudo install -m 644 /work/duka.service /etc/systemd/system/duka.service
sudo systemctl daemon-reload
sudo systemctl enable duka
sudo systemctl restart duka
