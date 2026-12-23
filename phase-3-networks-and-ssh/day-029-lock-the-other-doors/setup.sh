#!/usr/bin/env bash
# web-01 listens on a few ports and has one forgotten rule.
[ "$(hostname)" = web-01 ] || exit 0
mkdir -p /srv/p && echo "hello" > /srv/p/index.html
for port in 80 443 8000 9999; do
  systemd-run -q --unit "door-$port" python3 -m http.server "$port" --directory /srv/p
done
ufw allow 9999/tcp > /dev/null
for port in 80 443 8000 9999; do
  for _ in $(seq 225); do nc -z localhost "$port" && break; sleep 0.2; done
done
