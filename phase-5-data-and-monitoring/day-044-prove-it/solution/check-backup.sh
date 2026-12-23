#!/usr/bin/env bash
# Restore the backup $1 as duka_check, print "TABLE ROWS" for orders and products, and drop duka_check again.
# End with 1 if it can't be restored or products is empty.
set -euo pipefail
trap 'mysql -e "DROP DATABASE IF EXISTS duka_check"' EXIT
bash "$(dirname "$0")/restore-db.sh" "$1" duka_check
for table in orders products; do
  rows=$(mysql -N duka_check -e "SELECT COUNT(*) FROM $table")
  echo "$table $rows"
done
(( rows > 0 ))
