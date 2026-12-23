#!/usr/bin/env bash
# web-01: the shop and node_exporter. mon-01: Prometheus, Alertmanager and Grafana as services, and a stand-in for the phone.
if [ "$(hostname)" = web-01 ]; then
  systemd-run -q --unit duka -E DUKA_DATA=/tmp/duka.db -E PYTHONDONTWRITEBYTECODE=1 python3 /shop/duka.py
  systemctl start prometheus-node-exporter
  exit
fi
for u in prometheus alertmanager grafana; do useradd --system --no-create-home --shell /usr/sbin/nologin $u; done
mkdir -p /etc/prometheus /etc/alertmanager /etc/grafana/provisioning/{datasources,dashboards} /srv/phone
cat > /etc/prometheus/prometheus.yml <<'E'
global: {scrape_interval: 5s, evaluation_interval: 5s}
rule_files: [/etc/prometheus/alerts.yml]
alerting: {alertmanagers: [{static_configs: [{targets: ["127.0.0.1:9093"]}]}]}
scrape_configs:
  - {job_name: shop, static_configs: [{targets: ["web-01:8000"]}]}
  - {job_name: node, static_configs: [{targets: ["web-01:9100"]}]}
E
cat > /etc/grafana/provisioning/dashboards/files.yml <<'E'
apiVersion: 1
providers: [{name: files, type: file, options: {path: /etc/grafana/dashboards}}]
E
mkdir -p /etc/grafana/dashboards
service() {
  printf '[Service]\nUser=%s\nStateDirectory=%s\n%b\nExecStart=%s\nRestart=on-failure\nRestartSec=2\n[Install]\nWantedBy=multi-user.target\n' \
    "$1" "$1" "$3" "$2" > "/etc/systemd/system/$1.service"
}
service prometheus "/usr/local/bin/prometheus --config.file=/etc/prometheus/prometheus.yml --storage.tsdb.path=/var/lib/prometheus --web.listen-address=127.0.0.1:9090" ""
service alertmanager "/usr/local/bin/alertmanager --config.file=/etc/alertmanager/alertmanager.yml --storage.path=/var/lib/alertmanager --web.listen-address=127.0.0.1:9093 --cluster.listen-address=" ""
service grafana "/usr/share/grafana/bin/grafana server --homepath=/usr/share/grafana" "Environment=GF_PATHS_DATA=/var/lib/grafana GF_PATHS_LOGS=/var/lib/grafana GF_PATHS_PROVISIONING=/etc/grafana/provisioning\nEnvironment=GF_ANALYTICS_REPORTING_ENABLED=false GF_ANALYTICS_CHECK_FOR_UPDATES=false GF_PLUGINS_PREINSTALL_DISABLED=true"
cat > /srv/phone/phone.py <<'E'
import http.server
import json


class Phone(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        message = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        with open("/tmp/" + self.path.strip("/"), "a") as file:
            for alert in message["alerts"]:
                file.write(f"{alert['status']} {alert['labels']['alertname']}: {alert['annotations'].get('summary', '')}\n")
        self.send_response(200)
        self.end_headers()


http.server.ThreadingHTTPServer(("127.0.0.1", 9099), Phone).serve_forever()
E
systemd-run -q --unit phone python3 /srv/phone/phone.py
systemctl daemon-reload
