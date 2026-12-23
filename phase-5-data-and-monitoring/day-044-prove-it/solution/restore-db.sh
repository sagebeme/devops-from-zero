#!/usr/bin/env bash
# Load the backup $1 into a new database called $2. Refuse if it exists; if loading fails, remove it again.
set -euo pipefail
backup=${1:?Usage: restore-db.sh BACKUP NEW_DATABASE}
name=${2:?Usage: restore-db.sh BACKUP NEW_DATABASE}
gzip -t "$backup"
mysql -e "CREATE DATABASE \`$name\`"
if ! zcat "$backup" | mysql "$name"; then
  mysql -e "DROP DATABASE \`$name\`"
  echo "The backup couldn't be loaded." >&2
  exit 1
fi
