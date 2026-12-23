#!/usr/bin/env bash
# A practice certificate for the load balancer. The web servers start empty.
[ "$(hostname)" = lb-01 ] || exit 0
mkdir -p /etc/haproxy/certs && cd /etc/haproxy/certs || exit
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 60 -keyout duka.key -out duka.crt \
  -subj /CN=duka.test -addext subjectAltName=DNS:duka.test 2> /dev/null
chmod 600 duka.key
