#!/usr/bin/env bash
# Kata: Try, Try Again. Run the arguments as a command, up to 5 times, 0.2 seconds apart, until it works.
# If all 5 fail, end with the command's last exit code.
for (( try = 1; try <= 5; try++ )); do
  "$@" && exit 0
  code=$?
  sleep 0.2
done
exit "$code"
