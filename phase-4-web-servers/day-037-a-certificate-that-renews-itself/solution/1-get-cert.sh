#!/usr/bin/env bash
# Get a certificate for shop.duka.test from the practice CA, with the webroot /srv/duka/site.
sudo certbot certonly --webroot -w /srv/duka/site -d shop.duka.test --server https://acme-01:14000/dir \
  --non-interactive --agree-tos -m admin@duka.test
