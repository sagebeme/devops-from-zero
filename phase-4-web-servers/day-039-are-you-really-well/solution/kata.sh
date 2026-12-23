#!/usr/bin/env bash
# Kata: Close for Repairs. Arguments: a server's name, and "out" (drain it) or "in" (make it ready).
case "$2" in
  out) state=drain ;;
  in) state=ready ;;
  *)
    echo "Usage: $0 SERVER out|in" >&2
    exit 2
    ;;
esac
echo "set server webs/$1 state $state" | sudo nc -N -U /run/haproxy/admin.sock
