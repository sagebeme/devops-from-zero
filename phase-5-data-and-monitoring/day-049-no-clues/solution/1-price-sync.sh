#!/usr/bin/env bash
# Repair price-sync. strace shows which file it looks for and can't find.
set -euo pipefail
sudo mv /etc/duka/prices.cfg /etc/duka/prices.conf
