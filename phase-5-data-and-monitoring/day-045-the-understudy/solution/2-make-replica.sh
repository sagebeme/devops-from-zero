#!/usr/bin/env bash
# Make this server a replica of $1. The password is in COPIER_PASSWORD. The first copy comes over SSH.
set -euo pipefail
source=${1:?Usage: COPIER_PASSWORD=... make-replica.sh SOURCE_ADDRESS}
password=${COPIER_PASSWORD:?Set COPIER_PASSWORD}
sudo install -m 644 /work/replica.cnf /etc/mysql/mysql.conf.d/zz-replication.cnf
sudo systemctl restart mysql
sudo mysql -e "SET GLOBAL super_read_only = OFF; RESET BINARY LOGS AND GTIDS"
ssh -o StrictHostKeyChecking=accept-new "$source" \
  "sudo mysqldump --single-transaction --set-gtid-purged=ON --databases duka" | sudo mysql
sudo mysql <<SQL
CHANGE REPLICATION SOURCE TO SOURCE_HOST='$source', SOURCE_USER='copier', SOURCE_PASSWORD='$password',
  SOURCE_AUTO_POSITION=1, SOURCE_SSL=1;
START REPLICA;
SET GLOBAL super_read_only = ON;
SQL
