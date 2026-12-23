#!/usr/bin/env bash
# Programs behind a few doors: some open to everyone, one only to this server.
systemd-run -q --unit site python3 -m http.server 8000 --bind 0.0.0.0 --directory /srv
systemd-run -q --unit private python3 -m http.server 3306 --bind 127.0.0.1 --directory /srv
for _ in $(seq 225); do ss -tlnH | grep -q ':8000 ' && ss -tlnH | grep -q ':3306 ' && exit 0; sleep 0.2; done
exit 1
