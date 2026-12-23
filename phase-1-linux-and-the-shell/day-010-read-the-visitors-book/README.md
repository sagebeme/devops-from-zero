# Day 10: Read the Visitors' Book

## The brief

A web server writes one line for every page it sends. That file, the **access log**, is the first thing you read when a site misbehaves. Each line has the same parts in the same places, so today's tool, `awk`, treats it like a table: columns, conditions and totals.

```
203.0.113.7 - - [14/Mar/2026:09:15:02 +0300] "GET /products HTTP/1.1" 200 5120 "-" "Firefox"
```

That's the visitor's address, the time, what they asked for, the answer's **status code**, and its size in bytes. In status codes, 2xx means fine, 3xx "look over there", 4xx the visitor's mistake (404: no such page) and 5xx *your* mistake.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 10`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
awk '{print $1}' access.log              # column 1 of every line
awk '{print $9, $7}' access.log          # columns 9 and 7 with a space between
awk '$9 == 404' access.log               # only lines where column 9 is 404
awk '$9 >= 500 {print $7}' access.log    # a condition, then what to do
awk -F, '{print $2}' prices.csv          # -F: columns are split by commas
awk '{sum += $10} END {print sum}' access.log       # add up; print once at the end
awk '{n[$9]++} END {for (s in n) print s, n[s]}' access.log   # count per status
```

- **The shape is `condition { action }`**, run once for each line. No condition: every line. No action: print the line.
- `$1` is column 1, `$0` the whole line, `$NF` the last column, `NR` the line number.
- Columns are split at spaces, so in this log the page is `$7`, the status is `$9` and the size is `$10`.
- `n[$9]++` is a **counter for each different value**. It comes out in no special order, so pipe it to `sort`.
- `printf "%.1f\n", x` prints a number with one decimal place.
- `cut` is enough for "column 2 please". Reach for `awk` when you need a condition or a sum.

## Steps

```bash
./lab start 10
./lab shell
head /var/log/duka/access.log
```

All of these read `/var/log/duka/access.log`:

1. `0-visitors.sh`: print each visitor's address once, sorted.
2. `1-missing_pages.sh`: print each page that answered 404, once, sorted.
3. `2-our_fault.sh`: print how many answers were 500 or above. If there are none, print `0`.
4. `3-megabytes.sh`: print the total bytes sent, in megabytes (divide by 1000000), with one decimal place.
5. `4-by_status.sh`: print each status code and how many times it appears, like `200 14`, sorted by code.
6. `./lab test 10`

## The kata: Rush Hour

In `kata.sh`, print the busiest hour as two digits, like `09`. The time is in `$4`: `[14/Mar/2026:09:15:02`. Splitting the line at `:` instead of spaces puts the hour in `$2`.

## When you're stuck

- **awk prints nothing at all**: check for single quotes around the program. In double quotes, the shell swallows `$1` first.
- **`2-our_fault.sh` prints an empty line**: a counter nobody used is empty. Print `n + 0` to turn it into a number.
- **Your total is slightly off**: did you take the size (`$10`) or the status (`$9`)?

## Sources

- [The GNU Awk User's Guide](https://www.gnu.org/software/gawk/manual/gawk.html). (Ubuntu's `awk` is a smaller one called mawk; everything in this lesson works in both.)
- [Nginx: log format](https://nginx.org/en/docs/http/ngx_http_log_module.html)
- [HTTP status codes, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#name-status-codes)
