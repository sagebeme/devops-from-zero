#!/usr/bin/env bash
# The first argument is a URL that has moved. Print the address it points to.
curl -s -o /dev/null --max-time 5 -w '%{redirect_url}\n' "$1"
