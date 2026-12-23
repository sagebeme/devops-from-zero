# Kata: Shouting Labels. Print the item names from the flour category in capital letters, in the file's order.
grep ',flour,' /srv/duka/prices.csv | cut -d, -f1 | tr '[:lower:]' '[:upper:]'
