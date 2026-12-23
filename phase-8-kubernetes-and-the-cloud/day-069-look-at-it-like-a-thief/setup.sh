#!/usr/bin/env bash
# web-01: a server from somebody else, with its habits. (Reading this file spoils the day.)
[ "$(hostname)" = web-01 ] || exit 0
printf 'PasswordAuthentication yes\nPermitRootLogin yes\n' > /etc/ssh/sshd_config.d/10-support.conf
systemctl restart ssh

for u in kamau support; do useradd --create-home --shell /bin/bash $u; done
useradd --system --shell /usr/sbin/nologin duka
echo 'support ALL=(ALL) NOPASSWD: ALL' > /etc/sudoers.d/90-support
chmod 440 /etc/sudoers.d/90-support

install -D -m 644 /shop/duka.py /srv/duka/app/duka.py
install -d /etc/duka
printf 'SHOP_NAME=Duka Mpya\nDUKA_TOKEN=lab-only-7781\nDUKA_DATA=/var/lib/duka/duka.db\n' > /etc/duka/duka.env
install -d /srv/old
echo 'DB_PASSWORD=lab-only-1290' > /srv/old/backup.conf
chmod 644 /etc/duka/duka.env /srv/old/backup.conf
cat > /etc/systemd/system/duka.service <<'E'
[Unit]
Description=The shop
[Service]
User=duka
StateDirectory=duka
EnvironmentFile=/etc/duka/duka.env
AmbientCapabilities=CAP_NET_BIND_SERVICE
ExecStart=/usr/bin/gunicorn --chdir /srv/duka/app --bind 0.0.0.0:80 --no-control-socket duka:app
[Install]
WantedBy=multi-user.target
E
cat > /etc/systemd/system/file-share.service <<'E'
[Unit]
Description=For support: all files, easily reached
[Service]
ExecStart=/usr/bin/python3 -m http.server 9000 --directory /srv
[Install]
WantedBy=multi-user.target
E
systemctl daemon-reload
systemctl enable --quiet --now duka file-share 2> /dev/null
for _ in $(seq 450); do nc -z localhost 9000 && nc -z localhost 80 && break; sleep 0.1; done
