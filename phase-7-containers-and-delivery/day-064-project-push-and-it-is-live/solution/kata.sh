#!/usr/bin/env bash
# Kata: Which One Is Live? Print the live commit's line from git log, and how many commits of main aren't live. $1: server.
set -euo pipefail
live=$(curl -s "http://$1/" | grep -oE 'Version [0-9a-f]{7}' | cut -d ' ' -f 2)
git log -1 --format='%h %s' --abbrev=7 "$live"
echo "$(git rev-list --count "$live..main") commits waiting"
