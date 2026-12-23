#!/usr/bin/env bash
# Make the user prometheus, check /work/prometheus.yml, put the settings and the service in place, and start it.
set -euo pipefail
promtool check config /work/prometheus.yml
id prometheus > /dev/null 2>&1 || sudo useradd --system --no-create-home --shell /usr/sbin/nologin prometheus
sudo install -D -m 644 /work/prometheus.yml /etc/prometheus/prometheus.yml
sudo install -m 644 /work/prometheus.service /etc/systemd/system/prometheus.service
sudo systemctl daemon-reload
sudo systemctl enable prometheus
sudo systemctl restart prometheus
