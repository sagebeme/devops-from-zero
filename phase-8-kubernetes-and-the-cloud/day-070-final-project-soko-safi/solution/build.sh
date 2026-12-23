#!/usr/bin/env bash
# Build Soko Safi from empty servers, or bring back whatever is missing. Runs on control-01. Safe to run again.
set -euo pipefail
play site.yml
for _ in $(seq 60); do
  if curl -sf -m 2 --cacert ~/tls/soko.crt https://soko.test/readyz > /dev/null; then
    echo "Soko Safi is open."
    exit 0
  fi
  sleep 1
done
echo "The shop didn't open." >&2
exit 1
