# Day 12: Project: Who Visited Duka Letu?

## The brief

The website has been up for a week. The owner doesn't want to see a log file. They want five answers on one screen, and they'll want them again next week. So you write a script they can run any time.

It takes a log file and prints this, exactly:

```
Duka Letu visitors report
Requests: 1200
Visitors: 24
Top pages:
  412 /
  301 /products
  95 /about
Missing pages:
  40 /old-prices
Errors: 7
Busiest hour: 18
```

This is the first **project**: no new commands, everything from Days 1 to 11, and less help.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 12`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

- Counting and ranking from Day 7, columns and conditions from Day 10, arguments from Day 4, output from Day 6.
- The log has the same format as Day 10. It's bigger, and it has a trap: some visitors asked for `/products?page=2`. That's the same page as `/products`, so cut off everything from the `?` on. `sed 's/?.*//'` does it.
- `awk '{print "  " $1, $2}'` turns `uniq -c`'s wide spacing into two spaces, the count, one space and the page.

## Steps

```bash
./lab start 12
./lab shell
less /var/log/duka/access.log
bash /work/report.sh /var/log/duka/access.log
```

Write `starter/report.sh`. The log's path is the first argument.

1. Print the title and **Requests**: how many lines.
2. **Visitors**: how many different addresses.
3. **Top pages**: the 3 most requested pages, most first, counting every status. If two have the same count, the alphabetical one comes first. (`sort -k1,1nr -k2` sorts by column 1 as numbers, reversed, then by column 2.)
4. **Missing pages**: every page that answered 404, with counts, in the same order. If there are none, print nothing under the heading.
5. **Errors**: how many answers were 500 or above.
6. **Busiest hour**: two digits. If there's a tie, the earlier hour.
7. `./lab test 12`

Work on one line at a time, and check each against the log by hand before you go on.

## The kata: Robots at the Door

Most traffic on a small site isn't people. In `kata.sh`, print what share of the requests in the log (first argument) came from robots, as a whole number and a percent sign, like `12%`. Count a line as a robot if it contains `bot` in any capitals. Rounding: `printf "%.0f%%\n"` in awk.

## When you're stuck

- **`/products` appears twice in the top pages**: cut off the `?` part before counting.
- **The order of a tie is different**: use the two-part sort above in place of `sort -rn`.
- **`bash /work/report.sh` hangs**: you forgot the file argument, so a command is waiting for you to type. Ctrl-C.
- **Hard to see what's different?** Save your output, and compare it with the line-by-line failure from the test. A missing space is the usual one.

## Sources

Built from Days 1 to 11; see those days.
