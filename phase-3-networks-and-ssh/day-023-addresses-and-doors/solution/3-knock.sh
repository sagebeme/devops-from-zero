#!/usr/bin/env bash
# Arguments: host, port. Print "open" or "closed". Give up after 2 seconds.
if nc -z -w 2 "$1" "$2" 2> /dev/null; then
  echo "open"
else
  echo "closed"
fi
