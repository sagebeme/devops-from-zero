#!/usr/bin/env bash
# web-01 has the shop as a service, waiting for its settings.
[ "$(hostname)" = web-01 ] || exit 0
useradd --system --no-create-home --shell /usr/sbin/nologin duka
install -D -m 644 /shop/duka.py /srv/duka/app/duka.py
cat > /etc/systemd/system/duka.service <<'E'
[Unit]
Description=Duka Letu's shop

[Service]
User=duka
EnvironmentFile=/etc/duka/duka.env
ExecStart=/usr/bin/gunicorn --chdir /srv/duka/app --bind 0.0.0.0:8000 --threads 4 --no-control-socket duka:app
Restart=on-failure

[Install]
WantedBy=multi-user.target
E
systemctl daemon-reload
