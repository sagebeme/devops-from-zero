#!/usr/bin/env bash
# Usage: release.sh VERSION. Build the box IMAGE:VERSION, once and never again.
set -euo pipefail
cd "$(dirname "$0")"
image=${IMAGE:-duka}
version=${1:?Usage: release.sh VERSION}

if ! [[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  echo "A version looks like 1.4.0" >&2
  exit 1
fi
if docker image inspect "$image:$version" > /dev/null 2>&1; then
  echo "$image:$version exists already. Take the next number." >&2
  exit 1
fi
docker build -t "$image:$version" --build-arg VERSION="$version" shop
