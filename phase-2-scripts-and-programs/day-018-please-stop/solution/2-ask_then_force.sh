#!/usr/bin/env bash
# The first argument is a PID. Ask it to stop. If it's still there after about 2 seconds, force it.
# Print "stopped" if asking worked, or "forced".
kill "$1"
for (( i = 0; i < 20; i++ )); do
  if ! kill -0 "$1" 2> /dev/null; then
    echo "stopped"
    exit 0
  fi
  sleep 0.1
done
kill -KILL "$1"
echo "forced"
