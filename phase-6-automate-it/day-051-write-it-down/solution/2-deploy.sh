#!/usr/bin/env bash
# Usage: deploy.sh [--check] FOLDER. Make the server's files match FOLDER/files, and print each path that differed.
# With --check, change nothing, and end with 1 if something differs.
set -euo pipefail
check=false
if [ "${1:-}" = --check ]; then
  check=true
  shift
fi
repo=${1:?Usage: deploy.sh [--check] FOLDER}

different=0
while IFS= read -r file; do
  target=${file#"$repo/files"}
  if sudo cmp -s "$file" "$target"; then continue; fi
  echo "$target"
  different=1
  if ! $check; then sudo install -D -m 644 "$file" "$target"; fi
done < <(find "$repo/files" -type f | sort)

if $check; then exit "$different"; fi
if (( different )); then
  sudo nginx -t
  sudo systemctl reload nginx
fi
