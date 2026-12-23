#!/usr/bin/env bash
# Kata: Undo. Revert the last commit in the repo $1, and bring the server back.
set -euo pipefail
git -C "$1" revert --no-edit HEAD
bash "$(dirname "$0")/2-deploy.sh" "$1"
