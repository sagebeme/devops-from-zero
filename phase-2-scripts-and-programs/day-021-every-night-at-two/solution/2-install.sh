#!/usr/bin/env bash
# Install the two files as duka-report.service and duka-report.timer, and turn on the timer now and at every start-up.
set -euo pipefail
sudo install -m 644 /work/1-report.service /etc/systemd/system/duka-report.service
sudo install -m 644 /work/1-report.timer /etc/systemd/system/duka-report.timer
sudo systemctl daemon-reload
sudo systemctl enable --now duka-report.timer
