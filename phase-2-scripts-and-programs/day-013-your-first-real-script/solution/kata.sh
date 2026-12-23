#!/usr/bin/env bash
# Kata: And, Or. Run /srv/duka/health with only && and ||: print "shop is up" or "shop is down", and end with 0.
/srv/duka/health && echo "shop is up" || echo "shop is down"
