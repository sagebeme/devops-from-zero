#!/usr/bin/env bash
# Kata: How Long Have We Got? Print how many whole days the certificate in $1 is still valid. Under 14: exit code 1.
set -euo pipefail
end=$(openssl x509 -in "$1" -noout -enddate | cut -d= -f2)
days=$((($(date -d "$end" +%s) - $(date +%s)) / 86400))
echo "$days"
(( days >= 14 ))
