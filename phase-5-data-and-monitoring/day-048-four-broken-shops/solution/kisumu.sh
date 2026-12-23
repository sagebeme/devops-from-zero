#!/usr/bin/env bash
# Repair the shop in Kisumu, so that it stays repaired after a restart.
# The page from before the shop was still running and held port 80, so Nginx couldn't start.
set -euo pipefail
sudo systemctl disable --now old-site
sudo systemctl restart nginx
