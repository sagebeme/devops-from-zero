# Print the 2 suppliers with the most items, most first, with the count in front.
tail -n +2 /srv/duka/prices.csv | cut -d, -f3 | sort | uniq -c | sort -rn | head -n 2
