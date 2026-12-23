#!/usr/bin/env bash
# Check the settings, put them in place, and restart Prometheus, Alertmanager and Grafana. This file is given.
set -euo pipefail
promtool check rules /work/alerts.yml
amtool check-config /work/alertmanager.yml
jq empty /work/dashboard.json
sudo install -m 644 /work/alerts.yml /etc/prometheus/
sudo install -m 644 /work/alertmanager.yml /etc/alertmanager/
sudo install -m 644 /work/datasource.yml /etc/grafana/provisioning/datasources/
sudo install -m 644 /work/dashboard.json /etc/grafana/dashboards/
sudo systemctl enable prometheus alertmanager grafana
sudo systemctl restart prometheus alertmanager grafana
