#!/usr/bin/env bash
# Usage: update.sh VERSION. Update the shop. If the new version isn't well within 45 seconds, go back and end with 1.
set -euo pipefail
version=${1:?Usage: update.sh VERSION}
kubectl set image deployment/shop shop="duka-kube:$version"
if kubectl rollout status deployment/shop --timeout=45s; then exit 0; fi
echo "$version isn't well. Going back." >&2
kubectl rollout undo deployment/shop
kubectl rollout status deployment/shop --timeout=60s
exit 1
