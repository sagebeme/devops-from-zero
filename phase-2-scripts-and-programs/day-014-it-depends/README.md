# Day 14: It Depends

## The brief

"If it's after nine, the shop is closed. If the disk is nearly full, wake me up." Half of running servers is a machine making small decisions while you sleep. Today your scripts learn to decide.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 14`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
if [[ -f "$file" ]]; then
  echo "it's there"
elif [[ -d "$file" ]]; then
  echo "it's a folder"
else
  echo "nothing there"
fi
```

`[[ ... ]]` asks a question and leaves an exit code. **The spaces inside the brackets are required.**

| Text and files | | Numbers | |
|---|---|---|---|
| `[[ $a == "$b" ]]` | the same text | `(( a == b ))` | equal |
| `[[ $a != "$b" ]]` | different | `(( a < b ))` `(( a >= b ))` | compare |
| `[[ -z $a ]]` | empty | `(( a > 5 && a < 9 ))` | both |
| `[[ -f $p ]]` `[[ -d $p ]]` | a file / a folder | | |
| `[[ $a =~ ^[0-9]+$ ]]` | matches a pattern (Day 9) | | |

- Use `(( ))` for numbers. With `[[ 9 > 10 ]]` Bash compares *text*, and says yes.
- `if` works with any command, not just brackets: `if grep -q sugar list.txt; then`.

```bash
case "$1" in
  start)          echo "starting" ;;
  stop|halt)      echo "stopping" ;;
  *)              echo "Usage: $0 start|stop" >&2; exit 2 ;;
esac
```

- **`case`** is tidier than many `elif`s when you compare one thing with fixed words. `*` catches everything else.
- A **usage message** says how to run the script. By custom, wrong usage ends with code `2`, and `$#` is how many arguments came in.

## Steps

```bash
./lab start 14
./lab shell
```

1. `0-open_or_closed.sh`: the first argument is an hour, 0 to 23. The shop opens at 7 and closes at 21. Print `open` from 7 up to and including 20, `closed` otherwise.
2. `1-what_is_it.sh`: print `file`, `folder` or `missing` for the path in the first argument.
3. `2-till.sh`: `start` prints `till started`, `stop` prints `till stopped`, `restart` prints both, stop first. Anything else, or nothing, prints a usage message on standard error and ends with code 2.
4. `3-disk_level.sh`: the first argument is how full a disk is, like `87`. Print `OK` and end with 0; from 80, print `WARNING` and end with 1; from 90, print `CRITICAL` and end with 2. Monitoring tools have used those three codes for decades. If it isn't a whole number, print `UNKNOWN` and end with 3.
5. `./lab test 14`

## The kata: Delivery Fee

In `kata.sh`, the first argument is the distance in km and the second the order's total in shillings, both whole numbers. Print the fee: free (`0`) for orders of 3000 or more within 10 km; otherwise 100 up to 5 km, 200 up to 10 km, and `too far` beyond that, whatever the total.

## When you're stuck

- **`[[-f: command not found`**: put a space after `[[`.
- **`08: value too great for base`**: Bash reads a number starting with 0 as base 8. `$((10#$hour))` forces ordinary numbers. The tests use `8`, not `08`, but clocks don't.
- **The kata gives free delivery to someone 40 km away**: check the distance first.
- **`syntax error near unexpected token 'fi'`**: a missing `then`.

## Sources

- [Bash manual: conditional constructs](https://www.gnu.org/software/bash/manual/bash.html#Conditional-Constructs)
- [Monitoring plugins: exit codes](https://datatracker.ietf.org/doc/html/draft-kaestle-monitoring-plugins-interface-03)
