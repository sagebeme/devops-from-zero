#!/usr/bin/env bash
# Follow a request to the URL in the first argument, one step at a time, and say where it stopped.
# The README has the lines to print and the exit codes.
stop() {
  echo "Verdict: $1"
  exit "$2"
}

if ! [[ "$1" =~ ^(https?)://([^/:]+)(:([0-9]+))?(/.*)?$ ]]; then
  echo "Usage: $0 http://name[:port]/path" >&2
  exit 2
fi
name=${BASH_REMATCH[2]}
port=${BASH_REMATCH[4]}
if [[ -z "$port" ]]; then
  [[ "${BASH_REMATCH[1]}" == https ]] && port=443 || port=80
fi

echo "Name: $name"
address=$(getent ahostsv4 "$name" | awk 'NR == 1 {print $1}')
echo "Address: ${address:-not found}"
[[ -n "$address" ]] || stop "name problem" 3

echo "Port: $port"
if ! nc -z -w 3 "$address" "$port" 2> /dev/null; then
  echo "Connects: no"
  stop "connection problem" 4
fi
echo "Connects: yes"

read -r status server < <(curl -s -o /dev/null --max-time 10 -w '%{http_code} %header{x-served-by}\n' "$1")
echo "Status: $status"
echo "Served by: ${server:-unknown}"
if (( 10#$status >= 500 )); then
  stop "server problem" 5
elif (( 10#$status >= 400 )); then
  stop "wrong address or no permission" 6
fi
stop "ok" 0
