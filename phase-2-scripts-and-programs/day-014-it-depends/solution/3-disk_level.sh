#!/usr/bin/env bash
# The first argument is how full a disk is. Print OK (exit 0), WARNING from 80 (exit 1), CRITICAL from 90 (exit 2),
# or UNKNOWN if it isn't a whole number (exit 3).
if ! [[ "$1" =~ ^[0-9]+$ ]]; then
  echo "UNKNOWN"
  exit 3
elif (( $1 >= 90 )); then
  echo "CRITICAL"
  exit 2
elif (( $1 >= 80 )); then
  echo "WARNING"
  exit 1
fi
echo "OK"
