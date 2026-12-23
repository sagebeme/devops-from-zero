#!/usr/bin/env bash
# Kata: Take the Orders Home. Dump the database duka to the file $1. If the dump isn't complete, leave no file.
set -euo pipefail
file=${1:?Usage: kata.sh FILE}
trap 'rm -f "$file.part"' EXIT
# shellcheck disable=SC2016  # the container fills in its own password
docker compose exec -T db sh -c 'mysqldump --single-transaction -uroot -p"$MYSQL_ROOT_PASSWORD" duka' > "$file.part"
tail -n 1 "$file.part" | grep -q '^-- Dump completed'
mv "$file.part" "$file"
