#!/usr/bin/env bash
# Set up the shop's database on this server. $1 is the web server's address; the password is in DUKA_DB_PASSWORD.
# Safe to run again.
set -euo pipefail
web=${1:?Usage: DUKA_DB_PASSWORD=... setup-db.sh WEB_SERVER_ADDRESS}
password=${DUKA_DB_PASSWORD:?Set DUKA_DB_PASSWORD}

sudo ufw allow 22/tcp
sudo ufw allow from "$web" to any port 3306 proto tcp
sudo ufw default deny incoming
sudo ufw --force enable

sudo install -m 644 /work/0-duka.cnf /etc/mysql/mysql.conf.d/zz-duka.cnf
sudo systemctl enable mysql
sudo systemctl restart mysql

sudo mysql -e "CREATE DATABASE IF NOT EXISTS duka"
sudo mysql duka -e "SOURCE /shop/schema.sql"
sudo mysql <<SQL
CREATE USER IF NOT EXISTS 'duka'@'$web';
ALTER USER 'duka'@'$web' IDENTIFIED BY '$password';
GRANT SELECT ON duka.products TO 'duka'@'$web';
GRANT SELECT, INSERT ON duka.orders TO 'duka'@'$web';
SQL
