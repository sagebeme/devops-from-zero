#!/usr/bin/env bash
# Kata: Paying for Nothing. Print what could go from the list $1, and then "saves N a month".
awk -F, '
  NR == 1 { next }
  ($2 == "server" && $3 < 5) || ($2 ~ /^(disk|address)$/ && $4 == "") || ($2 == "backup" && $5 > 90) { print $1; sum += $6 }
  END { print "saves " sum + 0 " a month" }
' "$1"
