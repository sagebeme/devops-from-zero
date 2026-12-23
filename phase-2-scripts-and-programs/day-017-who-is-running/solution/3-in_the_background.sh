#!/usr/bin/env bash
# Start /srv/duka/count-stock in the background, with its output in ~/count.log and its PID in ~/count.pid.
# Don't wait for it.
nohup /srv/duka/count-stock > ~/count.log 2>&1 &
echo $! > ~/count.pid
