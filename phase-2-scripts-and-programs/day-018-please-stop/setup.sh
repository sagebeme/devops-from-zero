#!/usr/bin/env bash
# Two programs of Amina's: one tidies up when asked to stop, one ignores requests.
mkdir -p /srv/duka
cat > /srv/duka/stock-counter <<'E'
#!/bin/bash
echo counting > /tmp/half-written
trap 'rm -f /tmp/half-written; exit 0' TERM
while true; do sleep 1 & wait $!; done
E
cat > /srv/duka/label-printer <<'E'
#!/bin/bash
trap '' TERM INT HUP
while true; do sleep 1; done
E
chmod 755 /srv/duka/*
for p in stock-counter label-printer; do
  sudo -u amina bash -c "nohup /srv/duka/$p > /dev/null 2>&1 &"
done
sleep 0.5
