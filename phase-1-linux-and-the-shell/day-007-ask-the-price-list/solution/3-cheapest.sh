# Print the 3 cheapest items' full lines, cheapest first.
tail -n +2 /srv/duka/prices.csv | sort -t, -k4 -n | head -n 3
