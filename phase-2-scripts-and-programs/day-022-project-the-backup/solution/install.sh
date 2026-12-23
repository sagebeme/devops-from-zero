#!/usr/bin/env bash
# Put the scripts in /usr/local/bin as duka-backup and duka-restore, install the units, and turn on the timer.
set -euo pipefail
sudo install -m 755 /work/backup.sh /usr/local/bin/duka-backup
sudo install -m 755 /work/restore.sh /usr/local/bin/duka-restore
sudo install -m 644 /work/duka-backup.service /work/duka-backup.timer /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now duka-backup.timer
