# Day 16: Stop When It Breaks

## The brief

Here's a real kind of disaster. A script says `cd /srv/duka/old-photos` and then `rm -r ./*`. One day the folder is missing. The `cd` fails, Bash shrugs and carries on, and the `rm` empties whatever folder you happened to be in. **By default, Bash doesn't stop when a command fails.** Today you make it stop, and you split long scripts into named pieces.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 16`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
#!/usr/bin/env bash
set -euo pipefail
```

| Setting | Means |
|---|---|
| `-e` | stop at the first command that fails |
| `-u` | stop if I use a variable that was never set (usually a typo) |
| `-o pipefail` | a pipe fails if *any* part fails, not only the last |

Put that line at the top of every script that changes something. It isn't magic: a failure inside an `if`, or before `&&` or `||`, doesn't stop the script, because you're clearly dealing with it.

```bash
log() {                             # a function: a named piece of script
  echo "$(date +%T) $*" >&2         # $* is all its arguments as one text
}
log "copying the site"

publish() {
  local from=$1 to=$2               # local: these names exist only in here
  [[ -d $from ]] || return 1        # return: leave the function with an exit code
  cp -r "$from" "$to"
}
```

```bash
work=$(mktemp -d)                   # a new empty folder with a name nobody else has
trap 'rm -rf "$work"' EXIT          # run this when the script ends, however it ends
```

- **`trap ... EXIT`** is how a script tidies up even when it fails halfway.
- **Build it next door, then swap it in.** Copying straight over a live file means visitors can catch it half-written. Write the new version to another name, check it, then `mv`: on the same disk, `mv` swaps in one instant.
- `${1:?message}` stops with the message if the first argument is missing.

## Steps

```bash
./lab start 16
./lab shell
```

1. `0-stop.sh`: it's already written, and it has the bug from the brief. Make it stop, with a non-zero exit code, when anything fails. Don't change the other lines.
2. `1-log.sh`: a file of functions, not a script. Write `log`, which prints `[INFO] ` and its arguments on standard error, and `die`, which prints `[ERROR] ` and its arguments there and ends the script with code 1. Other scripts load it with `source /work/1-log.sh`.
3. `2-publish.sh`: arguments are a new page and the live page. If the new page is missing, or has no `</html>` in it, change nothing and fail. Otherwise put it live with the "next door, then swap" method.
4. `3-count_types.sh`: the first argument is a `.tar.gz` archive. Unpack it (`tar -xzf FILE -C FOLDER`) in a temporary folder, print how many files are in it, and always remove the temporary folder, even if the archive is broken. A broken archive must fail.
5. `./lab test 16`

## The kata: Try, Try Again

Networks fail for a second and then work. In `kata.sh`, write a script that runs a command up to 5 times until it works, waiting 0.2 seconds between tries: `bash /work/kata.sh curl -f http://web-01/`. End with 0 as soon as it works. If all 5 fail, end with the command's last exit code. (`"$@"` runs the arguments as a command.)

## When you're stuck

- **The script ends and you don't know why**: `bash -x script.sh` prints each command before running it.
- **`unbound variable`**: that's `-u` catching a typo or a missing argument. `${1:-}` means "the first argument, or nothing".
- **`((count++))` ends the script**: when the result is 0, it counts as a failure. Write `count=$((count + 1))`.
- **The kata stops after one try**: with `set -e`, the failing command ends the script. Put it in an `if`, or after `&&`/`||`.

## Sources

- [Bash manual: the set builtin](https://www.gnu.org/software/bash/manual/bash.html#The-Set-Builtin)
- [Bash manual: shell functions](https://www.gnu.org/software/bash/manual/bash.html#Shell-Functions)
- [BashFAQ 105: why set -e isn't magic](https://mywiki.wooledge.org/BashFAQ/105)
