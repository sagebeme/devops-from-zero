# Day 3: Read the Manual

## The brief

The shop's till writes a line to a file for every sale. The file is long, and it's still growing. The owner asks small questions: what were the first sales, what's the latest, how many are there? You could open the file in an editor, but on a busy server a file can be larger than the machine's memory. So you read just the part you need.

Then the bigger skill: answering your own questions with no internet, because the server carries its own manual.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 3`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
cat short.txt            # print a whole file
less long.txt            # read a page at a time. Space: next page, /word: search, q: quit
head -n 5 sales.log      # the first 5 lines
tail -n 5 sales.log      # the last 5 lines
tail -f sales.log        # keep showing new lines as they arrive. Ctrl-C to stop
wc -l sales.log          # word count; -l counts lines
man head                 # the manual page for head. q to quit
head --help              # a shorter version
apropos compress         # search all the manual pages' titles for a word
```

- **How to read a manual page:** `SYNOPSIS` shows the shape of the command. Things in `[square brackets]` are optional. `...` means "you can give several". `DESCRIPTION` explains each option. Inside `man`, type `/` and a word to search, `n` for the next match.
- A command can start from the middle too: `tail -n +3` prints *from* line 3 to the end. The manual page says so; go and find that line.
- `|` sends what one command prints into the next one. It's called a **pipe**, and Day 6 is all about it: `head -n 8 file | tail -n 1` prints only line 8.
- **Ctrl-C** stops a running command. **Tab** finishes a file name for you. The **up arrow** brings back your last command. Use Tab all day long: it's quicker and it can't misspell.
- **Would you rather ask an AI?** Try the manual first: it's free, and it describes the version on this server. Then read [Learning with AI tools](../../WORKING-WITH-AI.md).

## Steps

```bash
./lab start 3
./lab shell
less /var/log/duka/sales.log
```

1. `0-first_sales.sh`: print the first 3 lines of `/var/log/duka/sales.log`.
2. `1-latest_sale.sh`: print only the last line.
3. `2-how_many.sh`: print how many lines the file has, as a number only. (`wc -l FILE` also prints the name. `wc -l < FILE` doesn't: `<` feeds the file in without telling `wc` what it's called.)
4. `3-skip_the_heading.sh`: print `/srv/duka/prices.csv` without its first line, however long the file is.
5. `4-biggest_first.sh`: list the files in `/var/log/duka` one name per line, biggest first. Find the option for sorting by size in `man ls`.
6. `./lab test 3`

## The kata: Line Seven

In `kata.sh`, print only the 7th line of `/var/log/duka/sales.log`.

## When you're stuck

- **You're stuck in `less` or `man`**: press `q`.
- **The terminal just sits there**: `tail -f` is waiting for new lines. Ctrl-C.
- **`2-how_many.sh` prints a name too**: use `<`.
- **`4-biggest_first.sh` prints one long line in your terminal but passes**: `ls` uses columns for people and one name per line for programs. `-1` (the digit one) always gives one per line.

## Sources

- [man-pages project](https://www.kernel.org/doc/man-pages/)
- [GNU Coreutils: output of parts of files](https://www.gnu.org/software/coreutils/manual/coreutils.html#Output-of-parts-of-files)
