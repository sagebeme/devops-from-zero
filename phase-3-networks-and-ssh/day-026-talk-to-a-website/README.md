# Day 26: Talk to a Website

## The brief

A browser hides everything: what it asked for, what came back, and who it says it is. `curl` hides nothing. It's how you test a site from a server that has no screen, and how your scripts will talk to other people's systems. Duka Letu's shop now has an **API**: web addresses meant for programs, which answer with data and not with a page.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 26`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
curl http://web-02:8000/                 # get a page
curl -i URL                              # -i: show the answer's headers too
curl -I URL                              # only the headers (sends HEAD)
curl -L URL                              # follow "it's moved" answers
curl -s -o /dev/null -w '%{http_code}\n' URL     # only the status code. -s: no progress bar
curl --fail URL                          # exit code 22 if the answer is 400 or more
curl --max-time 5 URL                    # give up after 5 seconds. Always, in scripts
curl -H 'Authorization: Bearer XYZ' URL  # add a header
curl -X DELETE URL                       # another method
curl --json '{"product_id": 1}' URL      # send JSON with POST
```

- **A request** has a **method** (`GET` read, `POST` create, `PUT` replace, `DELETE` remove), a path, some **headers** (notes such as "I accept JSON"), and sometimes a body. **An answer** has a status code (Day 10), headers, and a body.
- **`curl` ends with 0 even for a 404**, because it did get an answer. In scripts you want `--fail`.
- **JSON** is text that programs exchange: `{"id": 1, "name": "Sugar"}` is one thing, `[ ... ]` a list. `jq` reads it:

```bash
curl -s URL | jq                         # pretty-print
curl -s URL | jq '.name'                 # one part, in quotes
curl -s URL | jq -r '.[].name'           # each item's name; -r: without quotes
curl -s URL | jq '.[] | select(.price_kes < 100)'      # only some
curl -s URL | jq 'length'                # how many
```

- **A token** is a long password for programs, sent in the `Authorization` header. Don't type it into a command: others can see it with `ps`, and it stays in your history. Take it from an environment variable, and never put it in the URL, because URLs land in logs.

## Steps

```bash
./lab start 26
./lab shell web-01
curl -i http://web-02:8000/api/products
```

The shop is at `http://web-02:8000`:

1. `0-status.sh`: print only the status code of the URL in the first argument. If nothing answers within 3 seconds, print `000`. (`curl` does that by itself.)
2. `1-names.sh`: print the names of the products in the category given as the first argument, one per line. The API takes `/api/products?category=dairy`.
3. `2-order.sh`: arguments are a product's id and a quantity. Order it (`POST /api/orders`, JSON with `product_id` and `quantity`, both numbers), and print only the total, `total_kes`. If the shop refuses, end with a non-zero code.
4. `3-orders.sh`: print how many orders there are, from `GET /api/orders`. It needs the token in the environment variable `DUKA_TOKEN`.
5. `4-where_did_it_go.sh`: the first argument is a URL that has moved. Print the address it points to (the `Location` header). `%{redirect_url}` is a `-w` word for that.
6. `./lab test 26`

## The kata: The Dearest Thing

In `kata.sh`, print the name of the most expensive product, using `jq`'s `max_by(.price_kes)`.

## When you're stuck

- **`&` in a URL starts something in the background**: put quotes around URLs.
- **`{"error":"send JSON"}`**: the header `Content-Type: application/json` is missing. `--json` adds it.
- **The order is refused although it looks right**: `"product_id": "1"` with quotes is text, not a number.
- **`jq: Cannot index array with string`**: it's a list. Go through it with `.[]` first.

## Sources

- [curl manual page](https://curl.se/docs/manpage.html)
- [jq manual](https://jqlang.org/manual/)
- [RFC 9110: HTTP](https://www.rfc-editor.org/rfc/rfc9110.html)
