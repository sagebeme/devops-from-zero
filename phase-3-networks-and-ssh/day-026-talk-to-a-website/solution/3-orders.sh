#!/usr/bin/env bash
# Print how many orders there are. The token is in the environment variable DUKA_TOKEN.
set -euo pipefail
curl -s --fail --max-time 5 -H "Authorization: Bearer $DUKA_TOKEN" http://web-02:8000/api/orders | jq 'length'
