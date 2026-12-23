#!/usr/bin/env bash
# Make the Secret shop with a random DUKA_TOKEN, unless it's there already. Prints no secret.
set -euo pipefail
if kubectl get secret shop > /dev/null 2>&1; then exit 0; fi
kubectl create secret generic shop --from-literal=DUKA_TOKEN="$(openssl rand -hex 16)"
