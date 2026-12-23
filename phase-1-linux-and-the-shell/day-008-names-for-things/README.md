# Day 8: Names for Things

## The brief

You typed the same long folder name eleven times yesterday. And the helper script you wrote only runs if you type its full path, while `ls` runs from anywhere. Both have the same answer: **variables**, names that stand for a value. One of them, `PATH`, decides which commands your shell can find.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 8`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
shop="Duka Letu"            # make one. NO spaces around =
echo "$shop"                # use it: $ in front
echo "${shop}_backup"       # braces show where the name ends
today=$(date +%F)           # keep what a command prints. %F is 2026-12-23
total=$((3 * 160))          # whole-number sums
export SHOP_PORT=8080       # also hand it to the programs you start from here
printenv SHOP_PORT          # what would a program see?
SHOP_PORT=9000 ./job        # set it for this one command only
```

- **Three kinds of quotes:**

| You write | You get |
|---|---|
| `"Hi $shop"` | `Hi Duka Letu`: variables work, spaces are safe |
| `'Hi $shop'` | `Hi $shop`: exactly what you typed |
| `$(date)` | what the command prints |

- **Put `"$quotes"` around variables, always.** Without them, `rm $file` with `file="my list.txt"` becomes `rm my list.txt`: two files, both wrong.
- A plain variable belongs to your shell. **`export`** makes it an **environment variable**, which programs you start can read. This is how real services get their settings and passwords (Day 34).
- **`PATH`** is a list of folders with `:` between them. When you type `ls`, the shell looks in each, in order. `command -v ls` shows what it found.

```bash
export PATH="$PATH:$HOME/bin"     # add a folder at the END; keep the old ones
```

- **Making it stick.** A variable dies with its shell. Bash reads `~/.bashrc` each time you open a terminal, so a line there comes back every time. `source ~/.bashrc` (or `. ~/.bashrc`) reads it now. An **alias** is a short name for a command: `alias ll='ls -la'`.

## Steps

```bash
./lab start 8
./lab shell
echo "$PATH" | tr ':' '\n'
```

1. `0-greeting.sh`: the environment variable `CUSTOMER` holds a name. Print `Karibu, NAME!`.
2. `1-dated_name.sh`: print today's backup name, like `duka-2026-12-23.tar.gz`, using today's real date.
3. `2-total.sh`: `PRICE` and `QTY` hold whole numbers. Print the price times the quantity.
4. `3-remember.bashrc` holds lines to add to a `.bashrc`: put `$HOME/bin` at the end of `PATH`, set `EDITOR` to `nano` for every program, and make the alias `logs` for `cd /var/log`.
5. `4-safe_copy.sh`: copy the file named in `SRC` to `~/copies/`. The name may have spaces.
6. `./lab test 8`

Try the first one with `CUSTOMER=Akinyi bash /work/0-greeting.sh`.

## The kata: Which One Wins?

In `kata.sh`, print the folder where the shell finds the command named by the first argument: for `ls`, print `/usr/bin`. `command -v` gives the full path, and `dirname` cuts off the last part.

## When you're stuck

- **`shop: command not found`**: spaces around the `=`.
- **`ls: command not found`, and everything else too**: you replaced `PATH` and forgot `$PATH` in the new value. Close the terminal and open a new one: nothing is damaged.
- **The greeting prints `$CUSTOMER`**: single quotes.
- **Bash says `event not found`** when you type `"Karibu!"` by hand: `!` has a special meaning at the prompt. It's fine in scripts.

## Sources

- [Bash manual: quoting](https://www.gnu.org/software/bash/manual/bash.html#Quoting)
- [Bash manual: startup files](https://www.gnu.org/software/bash/manual/bash.html#Bash-Startup-Files)
