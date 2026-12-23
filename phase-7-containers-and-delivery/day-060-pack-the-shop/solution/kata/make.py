"""Turn products.csv into index.html."""

import csv
import html

with open("products.csv", newline="") as source, open("index.html", "w") as page:
    page.write("<!doctype html><title>Prices</title><h1>Prices today</h1><ul>\n")
    for name, price in csv.reader(source):
        page.write(f"<li>{html.escape(name)}: KES {int(price)}</li>\n")
    page.write("</ul>\n")
