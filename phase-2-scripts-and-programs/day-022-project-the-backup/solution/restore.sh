#!/usr/bin/env bash
# Put the backup named by the first argument back into /srv/duka, replacing data.
# If it's damaged or missing, fail and leave the live data as it is.
set -euo pipefail
archive=${1:?Usage: duka-restore ARCHIVE}
next=$(mktemp -d /srv/duka/.restore-XXXXXX)
trap 'rm -rf "$next"' EXIT

tar -xzf "$archive" -C "$next"
test -d "$next/data"
if [[ -d /srv/duka/data ]]; then
  mv /srv/duka/data "$next/old"
fi
mv "$next/data" /srv/duka/data
echo "Restored $archive"
