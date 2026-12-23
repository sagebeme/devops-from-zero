#!/usr/bin/env bash
# control-01: the practice vault's password, and the customer's certificate. The other servers stay empty.
[ "$(hostname)" = control-01 ] || exit 0
cd /home/amina || exit
echo "practice-vault-only" > .vault-pass
mkdir -p tls
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 60 -keyout tls/soko.key -out tls/soko.crt \
  -subj /CN=soko.test -addext subjectAltName=DNS:soko.test 2> /dev/null
chown -R amina:amina .vault-pass tls
chmod 700 tls
chmod 600 .vault-pass tls/soko.key
