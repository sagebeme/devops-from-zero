#!/usr/bin/env bash
# A sales log, a price list, and log files of different sizes.
mkdir -p /var/log/duka /srv/duka
for i in $(seq 1 240); do printf '2026-03-01 sale %03d KES %d\n' "$i" $((i * 37 % 900 + 50)); done > /var/log/duka/sales.log
printf 'item,price_kes\nUnga 2kg,160\nSugar 1kg,150\nMilk 500ml,60\n' > /srv/duka/prices.csv
head -c 100 /dev/zero > /var/log/duka/errors.log
head -c 90000 /dev/zero > /var/log/duka/access.log
