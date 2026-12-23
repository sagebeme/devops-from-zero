#!/usr/bin/env bash
# Nginx with one site, and Git knows who's working.
git config --system user.name Amina
git config --system user.email amina@duka.test
echo '<h1>Duka Letu</h1>' > /var/www/html/index.html
cat > /etc/nginx/sites-available/duka <<'E'
server {
    listen 80 default_server;
    root /var/www/html;
    client_max_body_size 1m;
}
E
ln -sf /etc/nginx/sites-available/duka /etc/nginx/sites-enabled/duka
systemctl enable --quiet --now nginx 2> /dev/null
