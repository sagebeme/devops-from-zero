# Kata: Best Seller. Print the product with the highest total_kes in the CSV file $1, and that total.
import csv
import sys
from collections import Counter

totals = Counter()
with open(sys.argv[1], newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        totals[row["product"]] += int(row["total_kes"])
name, total = min(totals.items(), key=lambda item: (-item[1], item[0]))
print(name, total)
