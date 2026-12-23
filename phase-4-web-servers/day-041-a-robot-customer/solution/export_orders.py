# Write all orders of the shop (first argument) to a CSV file (second argument): order,product,quantity,total_kes
# The token is in DUKA_TOKEN. On any failure: the reason on standard error, exit code 1, and no file.
import csv
import os
import sys

import requests


def fetch(url, token=""):
    """Return the JSON at url. Raises requests.RequestException if the shop refuses or doesn't answer."""
    answer = requests.get(url, headers={"Authorization": f"Bearer {token}"}, timeout=5)
    answer.raise_for_status()
    return answer.json()


def main(base, path):
    try:
        products = {p["id"]: p for p in fetch(base + "/api/products")}
        orders = fetch(base + "/api/orders", os.environ.get("DUKA_TOKEN", ""))
    except requests.RequestException as error:
        print(f"The export failed: {error}", file=sys.stderr)
        return 1
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["order", "product", "quantity", "total_kes"])
        for order in orders:
            product = products[order["product_id"]]
            writer.writerow([order["id"], product["name"], order["quantity"], order["quantity"] * product["price_kes"]])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1].rstrip("/"), sys.argv[2]))
