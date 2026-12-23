# Day 9: Find the Pattern

## The brief

Customers leave phone numbers in every shape: `0712345678`, `+254712345678`, and sometimes just a prayer. You need the real ones. Searching for one exact word can't do it; you have to describe a *shape*. That's a **regular expression**, or regex: a small language for patterns. It looks like a cat walked over the keyboard until you know about ten pieces.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 9`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

| Write | Matches |
|---|---|
| `abc` | those letters |
| `.` | any one character |
| `[0-9]` `[a-z]` `[aeiou]` | one character from the set |
| `[^0-9]` | one character NOT in the set |
| `x*` `x+` `x?` | x: any number of times / once or more / once or not at all |
| `x{9}` `x{2,4}` | exactly 9 / between 2 and 4 |
| `^` `$` | the start / the end of the line |
| `(cat\|dog)` | cat or dog |
| `\.` | a real dot |

```bash
grep -E '^07[0-9]{8}$' phones.txt    # -E: the modern style in the table above. Always use it
grep -oE '[0-9]+' notes.txt          # -o: print only the part that matched
sed 's/old/new/' file                # replace the first match on each line, and print
sed 's/old/new/g' file               # every match
sed -E 's/^([0-9]+) (.*)$/\2: \1/'   # ( ) remembers a part; \1 and \2 put it back
sed -i.bak 's/old/new/' file         # change the file itself, keeping a copy as file.bak
```

- **Put single quotes around every pattern.** `$` and `*` mean something to the shell too.
- **Without `^` and `$` a pattern can match in the middle.** `07[0-9]{8}` is happy with `90712345678999`.
- **Globs (Day 2) are a different language.** In `ls *.txt`, `*` means anything. In a regex, `*` means "the thing before me, repeated".
- If your path has slashes, `sed` lets you use another divider: `sed 's|/old|/new|'`.

## Steps

```bash
./lab start 9
./lab shell
cat ~/phones.txt
```

1. `0-local_numbers.sh`: from `~/phones.txt`, print the lines that are *exactly* a local mobile number: `07` or `01`, then 8 digits, nothing else.
2. `1-order_numbers.sh`: from `~/messages.txt`, print only the order numbers, one per line. They look like `DL-` and 5 digits.
3. `2-international.sh`: print `~/phones.txt` with a leading `0` turned into `+254`. Leave other lines as they are.
4. `3-new_port.sh`: in `~/shop.conf`, change the line that sets `port` to `port = 8080`, whatever it was before. Change the file itself. Leave `report = daily` alone!
5. `4-no_comments.sh`: print `~/shop.conf` without its empty lines and without lines that start with `#`.
6. `./lab test 9`

## The kata: Hide the Number

In `kata.sh`, print `~/phones.txt` with the middle of every local number hidden, keeping the first 4 and last 2 digits: `0712345678` becomes `0712****78`. Other lines stay the same. Shops do this on receipts to protect customers.

## When you're stuck

- **`grep` finds nothing**: did you write `-E`? Without it, `{8}` and `+` are ordinary characters.
- **`report` changed too**: `port` also matches inside `report`. Start the pattern with `^`.
- **The kata prints `\1`**: the brackets that remember a part only work this way with `sed -E`.
- **`sed` printed the change, but the file is the same**: that's normal without `-i`.

## Sources

- [GNU grep: regular expressions](https://www.gnu.org/software/grep/manual/grep.html#Regular-Expressions)
- [GNU sed manual](https://www.gnu.org/software/sed/manual/sed.html)
