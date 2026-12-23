#!/usr/bin/env bash
# Install the settings file in $1 as /etc/ssh/sshd_config.d/10-duka.conf, check it, and reload SSH.
# If the check fails, take it away again and end with a non-zero code.
set -euo pipefail
target=/etc/ssh/sshd_config.d/10-duka.conf
sudo install -m 644 "$1" "$target"
if ! sudo sshd -t; then
  sudo rm "$target"
  echo "The settings have a mistake; nothing was changed." >&2
  exit 1
fi
sudo systemctl reload ssh
