#!/usr/bin/env bash
# Print "same" if DNS and this machine (getent) give the same address for the name in $1, "different" if not.
dns=$(dig +short A "$1" | head -n 1)
here=$(getent ahostsv4 "$1" | awk 'NR == 1 {print $1}')
if [[ "$dns" == "$here" ]]; then
  echo "same"
else
  echo "different"
fi
