#!/usr/bin/env bash
# Kata: 16:40. Bring back the orders that are in the backup $1 and missing from the live table. Change nothing else.
set -euo pipefail
trap 'mysql -e "DROP DATABASE IF EXISTS duka_check"' EXIT
bash "$(dirname "$0")/restore-db.sh" "$1" duka_check
mysql <<'SQL'
INSERT INTO duka.orders
SELECT * FROM duka_check.orders AS old
WHERE old.id NOT IN (SELECT id FROM (SELECT id FROM duka.orders) AS live);
SQL
