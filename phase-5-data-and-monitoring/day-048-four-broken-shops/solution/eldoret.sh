#!/usr/bin/env bash
# Repair the shop in Eldoret, so that it stays repaired after a restart.
# The firewall let in SSH and nothing else.
set -euo pipefail
sudo ufw allow 80/tcp
