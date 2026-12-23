#!/usr/bin/env bash
# acme-01 is a practice certificate authority. web-01 is the shop, and trusts acme-01's own web address.
set -e
if [ "$(hostname)" = acme-01 ]; then
  mkdir -p /etc/pebble && cd /etc/pebble
  openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 30 -keyout key.pem -out cert.pem \
    -subj /CN=acme-01 -addext subjectAltName=DNS:acme-01 2> /dev/null
  cat > config.json <<'E'
{"pebble": {"listenAddress": "0.0.0.0:14000", "managementListenAddress": "0.0.0.0:15000",
  "certificate": "/etc/pebble/cert.pem", "privateKey": "/etc/pebble/key.pem", "httpPort": 80, "tlsPort": 443,
  "ocspResponderURL": "", "externalAccountBindingRequired": false,
  "profiles": {"default": {"description": "64 days, like Let's Encrypt from February 2027", "validityPeriod": 5529600}}}}
E
  systemd-run -q --unit pebble -E PEBBLE_VA_NOSLEEP=1 -E PEBBLE_WFE_NONCEREJECT=0 pebble -config /etc/pebble/config.json
  for _ in $(seq 225); do nc -z localhost 14000 && exit 0; sleep 0.2; done
  exit 1
fi
mkdir -p /srv/duka/site && echo "<h1>Duka Letu, trusted</h1>" > /srv/duka/site/index.html
openssl s_client -connect acme-01:14000 < /dev/null 2> /dev/null | openssl x509 > /usr/local/share/ca-certificates/acme-01.crt
update-ca-certificates > /dev/null 2>&1
