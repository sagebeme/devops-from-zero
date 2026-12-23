#!/usr/bin/env bash
# Kata: Before the Invoice. File $1 has "YYYY-MM-DD KES" per day. Print "forecast N" for the month. End with 1 if N > $2.
set -euo pipefail
month=$(head -n 1 "$1" | cut -c 1-7)
days=$(date -d "$month-01 +1 month -1 day" +%d)
forecast=$(awk -v days="$days" '{ sum += $2 } END { printf "%.0f", sum / NR * days }' "$1")
echo "forecast $forecast"
(( forecast <= $2 ))
