#!/usr/bin/env bash
# Print each address with 5 or more failed passwords in the log file $1, as "COUNT ADDRESS", most first.
grep 'Failed password' "$1" | grep -oE 'from [0-9.]+' | awk '{print $2}' | sort | uniq -c | sort -rn | awk '$1 >= 5 {print $1, $2}'
