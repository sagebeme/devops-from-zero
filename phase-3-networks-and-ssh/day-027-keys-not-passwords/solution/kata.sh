#!/usr/bin/env bash
# Kata: Take Back the Key. Remove from the file $1 the lines whose last word is $2. Keep the permissions at 600.
set -euo pipefail
rest=$(awk -v comment="$2" '$NF != comment' "$1")
printf '%s\n' "$rest" > "$1"
chmod 600 "$1"
