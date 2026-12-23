# Day 7: Ask the Price List

## The brief

The owner has a price list with a few hundred lines and a lot of questions. Which items are milk? How many suppliers do we buy from? Who supplies the most? You can answer each one in a single line by joining five small tools with pipes.

The file is a **CSV**: one item per line, with commas between the parts.

```
item,category,supplier,price_kes
Unga 2kg,flour,Bidii Traders,160
Milk 500ml,dairy,Zuri Dairy,60
```

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 7`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
grep milk prices.csv           # keep the lines containing "milk"
grep -i milk prices.csv        # -i: capitals don't matter
grep -v milk prices.csv        # -v: keep the lines WITHOUT it
grep -c milk prices.csv        # -c: count the lines
grep -rn 8080 /etc/nginx       # -r: search a whole folder; -n: show line numbers
cut -d, -f2 prices.csv         # split each line at commas, keep part 2
sort                           # alphabetical
sort -n                        # by number, so 9 comes before 60
sort -t, -k4 -n                # split at commas, sort by part 4, as numbers
uniq                           # drop repeats that are NEXT TO each other
uniq -c                        # the same, with a count in front
tr '[:lower:]' '[:upper:]'                 # swap characters one for one
```

- **`uniq` only sees neighbours**, so `sort` almost always comes first.
- **The count-and-rank recipe**, which you'll use for the rest of your life:

```bash
... | sort | uniq -c | sort -rn | head -n 3
```

  Put the same things together, count each, biggest first, top three.

- Build a pipe one step at a time. Run it, look, then press the up arrow and add the next `|`.

## Steps

```bash
./lab start 7
./lab shell
less /srv/duka/prices.csv
```

All of these read `/srv/duka/prices.csv`. The first line is the heading, not an item.

1. `0-milk.sh`: print every line that mentions milk, with any capitals.
2. `1-not_dairy.sh`: print how many *items* are not in the `dairy` category. (Don't count the heading!)
3. `2-suppliers.sh`: print each supplier's name once, in alphabetical order.
4. `3-cheapest.sh`: print the 3 cheapest items' full lines, cheapest first.
5. `4-top_supplier.sh`: print the 2 suppliers with the most items, most first, with the count in front.
6. `./lab test 7`

## The kata: Shouting Labels

In `kata.sh`, print the item names from the `flour` category in capital letters, one per line, in the order of the file.

## When you're stuck

- **`supplier` shows up as a supplier**: skip the heading with `tail -n +2`, from Day 3.
- **9 comes after 160**: that's alphabetical order. Add `-n`.
- **The same supplier appears twice in `uniq -c`**: no `sort` before it.
- **A dairy item named "flour"-something trips you up**: searching for `flour` anywhere on the line isn't the same as the *category* being flour. Search for `,flour,` with its commas.

## Sources

- [GNU grep manual](https://www.gnu.org/software/grep/manual/grep.html)
- [GNU Coreutils: operating on sorted files](https://www.gnu.org/software/coreutils/manual/coreutils.html#Operating-on-sorted-files)
