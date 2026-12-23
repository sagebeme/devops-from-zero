#!/usr/bin/env bash
# A till service that has failed twice, and some log files.
mkdir -p /srv/duka /var/log/duka
cat > /srv/duka/till <<'E'
#!/bin/bash
# <N> at the start of a line sets its priority: 3 is err, 6 is info.
runs=$(cat /srv/duka/runs 2>/dev/null || echo 0)
echo $((runs + 1)) > /srv/duka/runs
echo "<6>till ready, run $((runs + 1))"
if (( runs < 2 )); then
  echo "<3>cannot open drawer $((runs + 1))"
  exit 1
fi
exec sleep infinity
E
chmod 755 /srv/duka/till
cat > /etc/systemd/system/duka-till.service <<'E'
[Service]
ExecStart=/srv/duka/till
Restart=on-failure
RestartSec=200ms
E
echo "one" > /var/log/duka/orders.log
systemctl daemon-reload
systemctl start duka-till
for _ in $(seq 225); do [ "$(cat /srv/duka/runs 2>/dev/null)" = 3 ] && break; sleep 0.2; done
sleep 0.5
journalctl --sync
