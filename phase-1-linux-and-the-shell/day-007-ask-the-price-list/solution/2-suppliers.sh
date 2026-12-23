# Print each supplier's name once, in alphabetical order.
tail -n +2 /srv/duka/prices.csv | cut -d, -f3 | sort | uniq
