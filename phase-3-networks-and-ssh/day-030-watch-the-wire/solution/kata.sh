#!/usr/bin/env bash
# Kata: What Do They Try? Print the 3 user names tried most often in the log file $1, most first, then alphabetical.
sed -nE 's/.*Failed password for (invalid user )?([^ ]+) from .*/\2/p' "$1" | sort | uniq -c | sort -k1,1nr -k2 | awk 'NR <= 3 {print $2}'
