#!/usr/bin/env bash
# Free the space of till.service's deleted log, and leave the service running.
set -euo pipefail
sudo systemctl restart till
