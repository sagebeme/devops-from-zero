#!/usr/bin/env bash
# Repair the outage. Safe to run again. Only web-01 and web-02 may reach MySQL afterwards.
# Runs on db-01. zz-tidy-up.cnf made MySQL listen on its own machine only. The worry behind it was right, so the firewall
# does that job now, and the file goes.
set -euo pipefail
sudo ufw allow 22/tcp
for web in web-01 web-02; do
  sudo ufw allow from "$(getent hosts "$web" | awk '{print $1}')" to any port 3306 proto tcp
done
sudo ufw default deny incoming
sudo ufw --force enable
sudo rm -f /etc/mysql/mysql.conf.d/zz-tidy-up.cnf
sudo systemctl restart mysql
