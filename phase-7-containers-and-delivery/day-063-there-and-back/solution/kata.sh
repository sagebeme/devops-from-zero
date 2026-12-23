#!/usr/bin/env bash
# Kata: Tidy the Shelf. Remove old versions of IMAGE. Keep the three highest, and the one in service.
set -euo pipefail
cd "$(dirname "$0")"
image=${IMAGE:-duka}
now=$(awk '$3 == "ok" {v = $2} END {print v}' releases.log)
docker images "$image" --format '{{.Tag}}' | sort -V | head -n -3 | while read -r version; do
  if [ "$version" != "$now" ]; then docker rmi "$image:$version"; fi
done
