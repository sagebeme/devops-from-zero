#!/usr/bin/env bash
# Kata: Which Step? For host $1 and port $2, print the first step that fails: name, port or http. Or ok.
if ! getent hosts "$1" > /dev/null; then
  echo "name"
elif ! nc -z -w 2 "$1" "$2"; then
  echo "port"
elif ! status=$(curl -s -m 5 -o /dev/null -w '%{http_code}' "http://$1:$2/") || (( status >= 500 )); then
  echo "http"
else
  echo "ok"
  exit 0
fi
exit 1
