#!/usr/bin/env bash
# The shop's folder, as Amina finds it.
mkdir -p /srv/duka/stock
printf 'Opening hours: 7am to 9pm\n' > /srv/duka/notice.txt
printf 'colour=green\n' > /srv/duka/.settings
printf 'maize flour\nsugar\nmilk\n' > /srv/duka/stock/shelf-a.txt
printf 'soap\nmatches\n' > /srv/duka/stock/shelf-b.txt
printf 'two crates of milk' | gzip > /srv/duka/delivery
