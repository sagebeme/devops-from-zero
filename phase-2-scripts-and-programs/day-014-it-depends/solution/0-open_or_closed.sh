#!/usr/bin/env bash
# The first argument is an hour, 0 to 23. Print "open" from 7 up to and including 20, "closed" otherwise.
if (( $1 >= 7 && $1 < 21 )); then
  echo "open"
else
  echo "closed"
fi
