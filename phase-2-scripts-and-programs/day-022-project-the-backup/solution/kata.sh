#!/usr/bin/env bash
# Kata: How Old Is It? Print "fresh" (exit 0) if the folder in the first argument has a duka-*.tar.gz less than
# 26 hours old, otherwise "stale" (exit 1).
if [[ -n "$(find "$1" -name 'duka-*.tar.gz' -mmin -1560)" ]]; then
  echo "fresh"
else
  echo "stale"
  exit 1
fi
