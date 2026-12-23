# Day 41: A Robot Customer

## The brief

How do you find out that the shop is broken? Today: a customer phones. You'd rather have a robot that visits every few minutes, does what a customer does, and complains before a person has to. Bash was fine for asking for one page. For reading data, checking it and explaining what's wrong, use a real programming language. On servers that usually means **Python**, which is already there.

New to Python? You'll need only the parts below. Read the example twice, and change things to see what happens.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 41`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```python
import sys                                   # tools for talking to the outside
import requests                              # tools for talking to websites

base = sys.argv[1]                           # the first argument, like $1

try:
    answer = requests.get(base + "/healthz", timeout=3)
except requests.RequestException as error:   # no answer at all
    print(f"FAIL healthz: {error}")
    sys.exit(1)                              # end with code 1

if answer.status_code != 200:
    print(f"FAIL healthz: status {answer.status_code}")

products = requests.get(base + "/api/products", timeout=3).json()     # JSON becomes lists and dictionaries
for product in products:
    print(product["name"], product["price_kes"])

names = {p["id"]: p["name"] for p in products}    # a dictionary: look a name up by its id
```

- **Indentation is grammar** in Python: the lines that belong to an `if` or a `for` are moved right by 4 spaces.
- **Always give `timeout`.** Without it, `requests` waits for ever, and a stuck robot tells you nothing.
- `raise_for_status()` turns a 4xx or 5xx answer into an error.
- `os.environ["DUKA_TOKEN"]` reads an environment variable. Secrets come from there, never from the code.
- `csv.writer(file)` writes a CSV properly, even when a name has a comma in it.

## Steps

```bash
./lab start 41
./lab shell
curl -s http://localhost:8000/api/products | jq
```

1. `check_shop.py BASE_URL`: three checks, one line each, in this order. Print `ok NAME`, or `FAIL NAME: ` and a reason. Always do all three. End with 1 if any failed.
   - `healthz`: `/healthz` answers 200
   - `readyz`: `/readyz` answers 200
   - `products`: `/api/products` answers 200 with a list that isn't empty, and each `price_kes` is more than 0. A shop that sells sugar for 0 shillings is broken, although every status says 200!
2. `export_orders.py BASE_URL FILE`: write all orders to a CSV file with the heading `order,product,quantity,total_kes`. The product is its *name*. `/api/orders` needs the token from `DUKA_TOKEN`. If anything fails, print the reason on standard error, end with 1, and leave no file behind.
3. `./lab test 41`

```bash
python3 /work/check_shop.py http://localhost:8000
DUKA_TOKEN=practice-only python3 /work/export_orders.py http://localhost:8000 ~/orders.csv
```

## The kata: Best Seller

In `kata.py`, the first argument is a CSV file like the one you just wrote. Print the product with the highest total in shillings, and that total: `Unga 2kg 960`. If two are equal, the one that comes first in the alphabet. `csv.DictReader` gives each line as a dictionary.

## When you're stuck

- **`KeyError: 'DUKA_TOKEN'`**: the variable isn't set. `os.environ.get(...)` gives `None` and doesn't fail.
- **`IndentationError`**: tabs and spaces are mixed. Use 4 spaces.
- **It stops after the first failure**: put each check in a function that returns a reason or nothing, and call all three.
- **An empty CSV is left behind after a failure**: fetch everything first, and open the file only at the end.

## Sources

- [Python tutorial](https://docs.python.org/3/tutorial/)
- [Requests: quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [Python: csv](https://docs.python.org/3/library/csv.html)
