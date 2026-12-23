#!/usr/bin/env bash
# Usage: count.sh NUMBER. Run this many pods of the shop, and wait until they're ready.
set -euo pipefail
kubectl scale deployment/shop --replicas="${1:?Usage: count.sh NUMBER}"
kubectl rollout status deployment/shop --timeout=60s
