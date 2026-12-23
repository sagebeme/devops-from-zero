#!/usr/bin/env bash
# Repair what audit.sh finds. Runs as Amina, and is safe to run again.
set -euo pipefail
printf 'PasswordAuthentication no\nPermitRootLogin no\n' | sudo tee /etc/ssh/sshd_config.d/00-duka.conf > /dev/null
sudo rm -f /etc/ssh/sshd_config.d/10-support.conf
sudo sshd -t
sudo systemctl reload ssh

if systemctl cat file-share > /dev/null 2>&1; then
  sudo systemctl disable --now file-share
  sudo rm /etc/systemd/system/file-share.service
  sudo systemctl daemon-reload
fi

sudo rm -f /etc/sudoers.d/90-support
if id support > /dev/null 2>&1; then sudo userdel --remove support 2> /dev/null; fi
sudo chmod 600 /etc/duka/duka.env
sudo rm -rf /srv/old  # an old copy of a password helps nobody. Change that password, too!

sudo ufw allow 22/tcp
sudo ufw allow 80,443/tcp
sudo ufw default deny incoming
sudo ufw --force enable
