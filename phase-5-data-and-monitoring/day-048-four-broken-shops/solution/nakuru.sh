#!/usr/bin/env bash
# Repair the shop in Nakuru, so that it stays repaired after a restart.
# The shop runs as duka, and its data folder belonged to root: "unable to open database file".
set -euo pipefail
sudo chown duka:duka /srv/duka/data
sudo systemctl restart duka
