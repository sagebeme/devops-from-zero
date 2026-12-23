#!/usr/bin/env bash
# Usage: deploy.sh VERSION. Put a version in service. If it doesn't get well, bring back the last good one and end with 1.
set -euo pipefail
cd "$(dirname "$0")"
image=${IMAGE:-duka}
version=${1:?Usage: deploy.sh VERSION}
touch releases.log
good=$(awk '$3 == "ok" {v = $2} END {print v}' releases.log)

# start VERSION: true if it's healthy within 60 seconds.
start() { SHOP_VERSION=$1 docker compose up -d --wait --wait-timeout 60; }

if ! docker image inspect "$image:$version" > /dev/null 2>&1; then
  echo "There is no $image:$version. release.sh makes it." >&2
  exit 1
fi
if start "$version"; then
  echo "$(date +%FT%T) $version ok" >> releases.log
  echo "$version is in service."
  exit 0
fi

echo "$(date +%FT%T) $version failed" >> releases.log
echo "$version didn't get well." >&2
if [ -n "$good" ]; then
  start "$good"
  echo "$good is back." >&2
fi
exit 1
