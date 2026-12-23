#!/usr/bin/env bash
# Put /work/duka-site.service in place (mode 644), make systemd read it, and run it now and at every start-up.
set -euo pipefail
sudo install -m 644 /work/duka-site.service /etc/systemd/system/duka-site.service
sudo systemctl daemon-reload
sudo systemctl enable --now duka-site
