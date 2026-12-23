#!/usr/bin/env bash
# Kata: Leak Check. Print FILE:LINE for every plain-text secret in the folder $1. End with 1 if there are any.
found=$(grep -rniE --exclude-dir=.git '(password|token|secret)[a-z0-9_-]*["'\'']?[[:space:]]*[:=][[:space:]]*[^[:space:]]' "$1" |
  grep -vE '[:=][[:space:]]*(!vault|["'\'']{2}[[:space:]]*$)|\{\{' | cut -d : -f 1,2)
[ -z "$found" ] && exit 0
echo "$found"
exit 1
