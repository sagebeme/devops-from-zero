# Visit the shop at the address in the first argument and do three checks: healthz, readyz, products.
# Print "ok NAME" or "FAIL NAME: reason" for each, and end with 1 if any failed.
import sys

import requests


def get(url):
    """Return the answer from url. Raises requests.RequestException if there's none, or the status isn't 200."""
    answer = requests.get(url, timeout=3)
    if answer.status_code != 200:
        raise requests.RequestException(f"status {answer.status_code}")
    return answer


def check_products(url):
    """Raise ValueError if the product list is empty or has a price that isn't more than 0."""
    products = get(url).json()
    if not products:
        raise ValueError("no products")
    for product in products:
        if product["price_kes"] <= 0:
            raise ValueError(f"{product['name']} costs {product['price_kes']}")


def main(base):
    checks = [("healthz", get, "/healthz"), ("readyz", get, "/readyz"), ("products", check_products, "/api/products")]
    failed = False
    for name, check, path in checks:
        try:
            check(base + path)
            print(f"ok {name}")
        except (requests.RequestException, ValueError, KeyError, TypeError) as error:
            print(f"FAIL {name}: {error}")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1].rstrip("/")))
