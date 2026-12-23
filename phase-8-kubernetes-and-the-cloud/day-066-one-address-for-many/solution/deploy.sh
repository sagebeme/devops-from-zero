#!/usr/bin/env bash
# Settings and secret first, then the shop, then its firewall. Waits until the shop is ready.
set -euo pipefail
cd "$(dirname "$0")"
kubectl apply -f config.yaml
bash secret.sh
kubectl apply -f shop.yaml -f policy.yaml
kubectl rollout status deployment/shop --timeout=90s
