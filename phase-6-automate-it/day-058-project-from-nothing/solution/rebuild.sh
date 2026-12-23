#!/usr/bin/env bash
# Rebuild the whole shop from empty servers, and say how long it took. Runs on control-01.
set -euo pipefail
SECONDS=0
play site.yml
opened=$((SECONDS + 60))
until curl -sf -m 2 http://lb-01/readyz > /dev/null; do
  if (( SECONDS > opened )); then
    echo "The shop didn't open." >&2
    exit 1
  fi
  sleep 1
done
echo "Open again after $SECONDS seconds"
