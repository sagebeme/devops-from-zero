#!/usr/bin/env bash
# Usage: update.sh VERSION. Bring a new version, one server at a time. Runs on control-01.
set -euo pipefail
play update.yml -e "shop_version=${1:?Usage: update.sh VERSION}"
