#!/usr/bin/env bash
# Dump the database duka to /var/backups/duka-db, check it's complete, and print the file's path.
# If the dump fails, leave no file behind.
set -euo pipefail
folder=/var/backups/duka-db
new="$folder/duka-$(date +%Y-%m-%d_%H%M%S).sql.gz"
install -d -m 700 "$folder"
trap 'rm -f "$new.part"' EXIT

mysqldump --single-transaction --quick duka | gzip > "$new.part"
zcat "$new.part" | tail -n 1 | grep -q '^-- Dump completed'
mv "$new.part" "$new"
echo "$new"
