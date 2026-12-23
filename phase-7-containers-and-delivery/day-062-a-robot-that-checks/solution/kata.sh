#!/usr/bin/env bash
# Kata: Pinned? Print FILE:LINE: ACTION for each action in the repo $1 that isn't pinned to a full commit number.
cd "$1/.github/workflows" || exit 2
loose=$(grep -HnoE '^[^#]*uses:[[:space:]]*[^[:space:]#]+' ./*.yml ./*.yaml 2> /dev/null |
  sed -E "s/^\.\///; s/^([^:]+:[0-9]+):.*uses:[[:space:]]*[\"']?([^\"']+)[\"']?$/\1: \2/" |
  grep -vE ': \./|@[0-9a-f]{40}$')
[ -z "$loose" ] && exit 0
echo "$loose"
exit 1
