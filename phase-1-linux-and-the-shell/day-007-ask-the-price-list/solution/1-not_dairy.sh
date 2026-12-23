# Print how many items are not in the dairy category.
tail -n +2 /srv/duka/prices.csv | grep -vc ',dairy,'
