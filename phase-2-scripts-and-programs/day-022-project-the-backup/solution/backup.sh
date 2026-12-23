#!/usr/bin/env bash
# Back up /srv/duka/data to /var/backups/duka, check it, keep the newest 7, and print the new file's path.
# If anything fails, end with a non-zero code and delete no old backup.
set -euo pipefail
folder=/var/backups/duka
new="$folder/duka-$(date +%Y-%m-%d_%H%M%S).tar.gz"

mkdir -p "$folder"
trap 'rm -f "$new.part"' EXIT
tar -czf "$new.part" -C /srv/duka data
tar -tzf "$new.part" > /dev/null
mv "$new.part" "$new"

find "$folder" -name 'duka-*.tar.gz' | sort | head -n -7 | while read -r old; do
  rm "$old"
done
echo "$new"
