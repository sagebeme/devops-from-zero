#!/usr/bin/env bash
# Kata: Where Did the Time Go? For the URL in $1, print "connect N wait N" in whole milliseconds.
curl -s -o /dev/null -w '%{time_connect} %{time_starttransfer}\n' "$1" |
  awk '{printf "connect %d wait %d\n", $1 * 1000, ($2 - $1) * 1000}'
