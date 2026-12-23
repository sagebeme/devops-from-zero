#!/usr/bin/env bash
# Usage: page.sh NAME PORT. Serve the folder page/ on 127.0.0.1:PORT, read-only, with at most 64 MB of memory.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
docker run -d --name "$1" -p "127.0.0.1:$2:80" -v "$here/page:/usr/share/nginx/html:ro" --memory 64m nginx:1.30-alpine
