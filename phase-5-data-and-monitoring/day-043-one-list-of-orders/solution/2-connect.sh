#!/usr/bin/env bash
# Point this web server's shop at the database server $1. The password is in DUKA_DB_PASSWORD.
set -euo pipefail
db=${1:?Usage: DUKA_DB_PASSWORD=... connect.sh DATABASE_SERVER_ADDRESS}
password=${DUKA_DB_PASSWORD:?Set DUKA_DB_PASSWORD}
sudo mkdir -p /etc/duka
sudo install -m 600 /dev/null /etc/duka/duka.env
sudo tee /etc/duka/duka.env > /dev/null <<E
SHOP_NAME=Duka Letu
DUKA_DB_HOST=$db
DUKA_DB_USER=duka
DUKA_DB_PASSWORD=$password
DUKA_DB_NAME=duka
E
sudo systemctl enable duka
sudo systemctl restart duka
