#!/usr/bin/env bash
# Three faults that say little. (Reading this file spoils the day.)
install -d /etc/duka
echo "source=wholesale" > /etc/duka/prices.cfg
cat > /usr/local/bin/price-sync <<'E'
#!/usr/bin/python3 -S
import sys
try:
    settings = open("/etc/duka/prices.conf").read()
except OSError:
    sys.exit("Something went wrong.")
print("Prices are up to date, from", settings.split("=")[1].strip())
E
chmod 755 /usr/local/bin/price-sync

echo '<h1>Duka Letu</h1>' > /var/www/html/index.html
printf 'server {\n    listen 80 default_server;\n    root /var/www/html;\n}\n' > /etc/nginx/sites-enabled/duka
sed -i 's/^worker_processes .*/worker_processes 1;/' /etc/nginx/nginx.conf
install -d /etc/systemd/system/nginx.service.d
printf '[Service]\nLimitNOFILE=40\n' > /etc/systemd/system/nginx.service.d/basic.conf

cat > /etc/systemd/system/till.service <<'E'
[Unit]
Description=The till's log writer
[Service]
ExecStart=/bin/bash -c 'exec 3>> /var/log/till.log; head -c 60000000 /dev/zero >&3; while true; do echo "sold" >&3; sleep 1; done'
[Install]
WantedBy=multi-user.target
E
systemctl daemon-reload
systemctl enable --quiet nginx till 2> /dev/null
systemctl start nginx till
for _ in $(seq 100); do [ "$(stat -c %s /var/log/till.log 2> /dev/null || echo 0)" -ge 60000000 ] && break; sleep 0.1; done
rm /var/log/till.log
