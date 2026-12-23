#!/usr/bin/env bash
# Print only the status code of the URL in the first argument; 000 if nothing answers within 3 seconds.
curl -s -o /dev/null --max-time 3 -w '%{http_code}\n' "$1"
