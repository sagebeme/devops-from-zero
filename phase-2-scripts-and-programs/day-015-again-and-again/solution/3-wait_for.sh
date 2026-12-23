#!/usr/bin/env bash
# Wait for the file in the first argument, looking up to $2 times, half a second apart.
# Print "ready" and end with 0, or "gave up" and end with 1.
for (( try = 1; try <= $2; try++ )); do
  if [[ -e "$1" ]]; then
    echo "ready"
    exit 0
  fi
  sleep 0.5
done
echo "gave up"
exit 1
