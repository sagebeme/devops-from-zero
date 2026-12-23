#!/usr/bin/env bash
# start: "till started". stop: "till stopped". restart: both, stop first.
# Anything else: a usage message on standard error, and exit code 2.
case "$1" in
  start) echo "till started" ;;
  stop) echo "till stopped" ;;
  restart)
    echo "till stopped"
    echo "till started"
    ;;
  *)
    echo "Usage: $0 start|stop|restart" >&2
    exit 2
    ;;
esac
