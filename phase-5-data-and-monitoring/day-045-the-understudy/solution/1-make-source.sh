#!/usr/bin/env bash
# Make this server the source. $1 is the replica's address; the password is in COPIER_PASSWORD.
set -euo pipefail
replica=${1:?Usage: COPIER_PASSWORD=... make-source.sh REPLICA_ADDRESS}
password=${COPIER_PASSWORD:?Set COPIER_PASSWORD}
sudo install -m 644 /work/source.cnf /etc/mysql/mysql.conf.d/zz-replication.cnf
sudo systemctl restart mysql
sudo mysql <<SQL
CREATE USER IF NOT EXISTS 'copier'@'$replica';
ALTER USER 'copier'@'$replica' IDENTIFIED BY '$password' REQUIRE SSL;
GRANT REPLICATION SLAVE ON *.* TO 'copier'@'$replica';
SQL
