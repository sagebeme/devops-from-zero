#!/usr/bin/env bash
# The same shop on every server, and then a different fault on each. (Reading this file spoils the day.)
useradd --system --no-create-home --shell /usr/sbin/nologin duka
install -D -m 644 /shop/duka.py /srv/duka/app/duka.py
install -d -o duka -g duka -m 750 /srv/duka/data
cat > /etc/systemd/system/duka.service <<'E'
[Unit]
Description=Duka Letu's shop
[Service]
User=duka
Environment=DUKA_DATA=/srv/duka/data/duka.db
ExecStart=/usr/bin/gunicorn --chdir /srv/duka/app --bind 127.0.0.1:8000 --no-control-socket --capture-output duka:app
Restart=on-failure
[Install]
WantedBy=multi-user.target
E
cat > /etc/nginx/sites-available/duka <<'E'
server {
    listen 80 default_server;
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
    }
}
E
rm -f /etc/nginx/sites-enabled/default
ln -s /etc/nginx/sites-available/duka /etc/nginx/sites-enabled/duka
systemctl daemon-reload
systemctl enable --quiet nginx duka 2> /dev/null

case $(hostname) in
  kisumu)
    install -d /srv/old-site
    echo '<h1>Coming soon!</h1>' > /srv/old-site/index.html
    printf '[Unit]\nDescription=The page from before the shop\n[Service]\nExecStart=/usr/bin/python3 -m http.server 80 --directory /srv/old-site\n[Install]\nWantedBy=multi-user.target\n' \
      > /etc/systemd/system/old-site.service
    systemctl daemon-reload
    systemctl enable --quiet --now old-site 2> /dev/null
    for _ in $(seq 450); do nc -z localhost 80 && break; sleep 0.1; done
    ;;
  nakuru) chown root:root /srv/duka/data ;;
  eldoret) { ufw allow 22/tcp; ufw default deny incoming; ufw --force enable; } > /dev/null ;;
  thika) sed -i 's/127.0.0.1:8000/127.0.0.1:8080/' /etc/nginx/sites-available/duka ;;
esac
systemctl start duka
systemctl start nginx 2> /dev/null || true
