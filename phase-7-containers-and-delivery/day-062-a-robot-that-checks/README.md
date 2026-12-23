# Day 62: A Robot That Checks

## The brief

Wanjiru changes one character in the shop, tries the home page, and sends it live. Orders now cost `price + quantity` and not `price × quantity`. Nobody notices for two days. From today, no change goes anywhere before a robot has run every check. It never forgets, and it's never in a hurry. That's **continuous integration**, CI.

## What you'll use

**Where:** on your laptop, with Docker. There's no practice server today: you start the containers yourself. This is your real Docker, so only stop or remove containers, images and volumes that you made for the course.

**A test** is a small program that uses yours and checks the answer. With **pytest**, each function that starts with `test_` is one:

```python
def test_price_times_quantity(client):
    answer = client.post("/api/orders", json={"product_id": 1, "quantity": 2})
    assert answer.status_code == 201
    assert answer.json["total_kes"] == 320
```

**A test that can't fail is worth nothing.** Break the program on purpose. Does the test go red? Put it back.

**GitHub Actions** runs a list of commands on a fresh machine whenever something is pushed. The list is a file in `.github/workflows/`:

```yaml
name: Test
on:
  push:
  pull_request:
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      - run: ./ci.sh
```

- **`permissions: contents: read`**: the robot may read your code, and nothing else.
- **`uses:` runs somebody else's code** with your repo in its hands. A tag like `v7` can be moved to other code tomorrow. The long number can't. So pin the number, and write the version behind it for people.
- **Put the checks in a script**, `ci.sh`, and let the workflow call it. Then you can run exactly the same on your laptop, without pushing to find out.
- **CI is only half of it.** In the repo's settings on GitHub, a *ruleset* can demand that the check is green before anything gets into `main`.

**Needs an account:** running it for real needs a free GitHub account. **Not tested here:** the tests check the workflow file with `actionlint`, and run `ci.sh` in a container like the robot's. They don't run it on GitHub.

## Steps

`duka.py` and `requirements.txt` are given. `test_shop.py` has the beginning: `client`, which lets a test ask the shop without starting a server.

1. `test_shop.py`: at least four tests:
   - the total is price times quantity
   - an order with quantity 0 is refused (400)
   - an order for product 999 gives a 404
   - `/api/orders` needs the token: 401 without it, and 200 with the header `Authorization: Bearer test-token`
2. `ci.sh`: `ruff check .` (it reads Python as ShellCheck reads Bash), then `python -m pytest`. It stops at the first failure.
3. `.github/workflows/test.yml`: on every push and pull request: check out, Python 3.14 (`actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0`), install `requirements.txt`, run `ci.sh`. Read-only, and at most 10 minutes.
4. `./lab test 62`. It also breaks the shop in four ways, and looks whether your tests notice.

To run it yourself: `python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && bash ci.sh`

## The kata: Pinned?

In `kata.sh`: the argument is a repo's folder. For every `uses:` in `.github/workflows/*.yml` or `*.yaml` that isn't pinned to a 40-character number, print `FILE:LINE: ACTION`, and end with 1. Actions from the repo itself (`./...`) are fine.

## When you're stuck

- **Tests influence each other**: each needs its own database. `client` takes care of that, so use it.
- **Green on your laptop, red on GitHub**: something exists only on your laptop. A file you didn't `git add`? A library that's not in `requirements.txt`?
- **`Permission denied: ./ci.sh`** on GitHub: Git remembers whether a file can be run. `git update-index --chmod=+x ci.sh`, or write `bash ci.sh`.
- **`python-version: 3.10`** becomes 3.1: YAML reads a number. Quotes!

## Sources

- [GitHub Actions: workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) and [secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [pytest: get started](https://docs.pytest.org/en/stable/getting-started.html)
- [actionlint](https://github.com/rhysd/actionlint)
