#!/usr/bin/env bash
# Make ca.key, ca.crt, duka.key and duka.crt in the folder $1, for duka.test and www.duka.test, valid for 60 days.
# The keys get mode 600.
set -euo pipefail
mkdir -p "$1"
cd "$1"
umask 077
ec=(-newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes)
openssl req -x509 "${ec[@]}" -days 365 -keyout ca.key -out ca.crt -subj "/CN=Duka Practice CA"
openssl req -new "${ec[@]}" -keyout duka.key -out duka.csr -subj "/CN=duka.test" \
  -addext "subjectAltName=DNS:duka.test,DNS:www.duka.test"
openssl x509 -req -in duka.csr -CA ca.crt -CAkey ca.key -days 60 -copy_extensions copy -out duka.crt
rm duka.csr
chmod 644 ca.crt duka.crt
