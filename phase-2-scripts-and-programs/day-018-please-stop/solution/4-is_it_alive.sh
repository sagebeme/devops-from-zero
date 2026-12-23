#!/usr/bin/env bash
# The first argument is a PID file. Print "running" if the process in it exists, "not running" otherwise.
if [[ -f "$1" && -d "/proc/$(cat "$1")" ]]; then
  echo "running"
else
  echo "not running"
fi
