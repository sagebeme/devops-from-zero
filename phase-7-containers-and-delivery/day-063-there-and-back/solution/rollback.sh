#!/usr/bin/env bash
# Deploy the version that was ok before the present one.
set -euo pipefail
cd "$(dirname "$0")"
before=$(awk '$3 == "ok" && $2 != now {before = now; now = $2} END {print before}' releases.log)
if [ -z "$before" ]; then
  echo "There's no earlier version." >&2
  exit 1
fi
bash deploy.sh "$before"
