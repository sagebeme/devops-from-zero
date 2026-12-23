#!/usr/bin/env bash
# SSH, 80 and 443 open to everyone, everything else incoming refused, outgoing allowed, firewall on. SSH first!
set -euo pipefail
sudo ufw allow 22/tcp
sudo ufw allow 80,443/tcp
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw --force enable
