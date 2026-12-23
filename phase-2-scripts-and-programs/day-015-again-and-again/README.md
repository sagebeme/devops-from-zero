# Day 15: Again and Again

## The brief

Forty photos came from the photographer with the wrong ending. Twelve servers need the same check. A job must wait until a file arrives. When you catch yourself doing the same thing a third time, it's time for a **loop**.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 15`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
for item in bread milk sugar; do       # once for each word
  echo "$item"
done

for photo in ./*.jpeg; do              # once for each matching file
  echo "$photo"
done

for arg in "$@"; do ...; done          # once for each argument, spaces kept safe
for (( i = 1; i <= 5; i++ )); do ...; done     # count from 1 to 5

while read -r line; do                 # once for each line of a file
  echo "$line"
done < list.txt

while IFS=, read -r name price; do     # split each line at commas into variables
  echo "$name costs $price"
done < prices.csv

until [[ -f ready.txt ]]; do sleep 1; done     # keep going until it's true
```

- `break` leaves the loop. `continue` skips to the next round.
- **Never loop over `$(ls)` or `$(cat file)`.** They split at every space, so `front door.jpeg` becomes two things. Use a glob for files and `while read` for lines.
- If nothing matches, `./*.jpeg` stays as those exact letters. `[[ -e "$photo" ]] || continue` skips it.
- **`${name%.jpeg}`** is the value of `name` without `.jpeg` at the end. `${name%.jpeg}.jpg` changes the ending.
- `IFS` is what `read` splits at. `-r` keeps backslashes as they are.
- **A loop that waits needs a limit.** Without one, a script can hang for a week and nobody notices.

## Steps

```bash
./lab start 15
./lab shell
ls ~/photos
```

1. `0-price_tags.sh`: print `Tag: X` for each argument.
2. `1-rename_photos.sh`: in `~/photos`, rename every `.jpeg` to `.jpg`. If there are none, do nothing and complain about nothing.
3. `2-stock_value.sh`: `~/stock.csv` has lines like `sugar,12,150`: name, how many, price each. Print `NAME: VALUE` for each line, then `Total: SUM`.
4. `3-wait_for.sh`: wait until the file named by the first argument exists, looking up to as many times as the second argument says, half a second apart. Print `ready` and end with 0 if it came, or `gave up` and end with 1.
5. `./lab test 15`

## The kata: Dozens

In `kata.sh`, print the price of 1 to 12 of something that costs what the first argument says, one per line, like `3 x 60 = 180`.

## When you're stuck

- **The total is 0 or missing**: `cat file | while read` runs the loop in a second shell, and its variables vanish with it. Use `done < file`.
- **The last line of the CSV is ignored**: the file has no line ending at its end, and `read` reports failure although it did read the text. `while IFS=, read -r a b c || [[ -n $a ]]; do` handles that.
- **`mv: cannot stat './*.jpeg'`**: the "nothing matched" case.
- **An endless loop**: Ctrl-C, then check that something in the loop changes.

## Sources

- [Bash manual: looping constructs](https://www.gnu.org/software/bash/manual/bash.html#Looping-Constructs)
- [ShellCheck SC2045: iterating over ls](https://www.shellcheck.net/wiki/SC2045)
