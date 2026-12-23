#!/usr/bin/env bash
# Usage: bill.sh PRICES PLAN. Print "COST THING" for each line of the plan, the dearest first, and then "TOTAL total".
set -euo pipefail
costs=$(awk -F, '
  FNR == 1 { next }
  FNR == NR { unit[$1] = $2; price[$1] = $3; next }
  { printf "%.4f %s\n", $3 * price[$2] * (unit[$2] == "hour" ? $4 : 1), $1 }
' "$1" "$2")
sort -rn <<< "$costs" | awk '{ sum += $1; $1 = sprintf("%.0f", $1); print } END { printf "%.0f total\n", sum }'
