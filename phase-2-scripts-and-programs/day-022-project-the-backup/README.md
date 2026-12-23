# Day 22: Project: The Backup That Runs Itself

## The brief

Duka Letu's orders are in `/srv/duka/data`. If that disk dies tonight, so does the shop. You'll build a **backup** that runs every night, keeps a week of copies, refuses to pretend it worked when it didn't, and, most important, comes with a script that puts everything back. A backup nobody has ever restored is a wish.

Four files:

```
backup.sh             make one backup, check it, delete the old ones
restore.sh            put a backup back
duka-backup.service   runs backup.sh
duka-backup.timer     starts it every night
install.sh            puts all of that in place
```

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 22`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

- `tar -czf OUT.tar.gz -C /srv/duka data` packs the folder `data`, squeezed. `-C` first goes to `/srv/duka`, so the archive holds `data/...` and not the full path.
- `tar -tzf FILE > /dev/null` reads the whole archive and fails if it's damaged.
- `set -euo pipefail` and "next door, then swap", from Day 16. A half-made backup mustn't look like a finished one.
- `date +%Y-%m-%d_%H%M%S` gives names whose alphabetical order is also their order in time. So `ls | sort | head -n -7` lists everything except the newest 7.
- `install -m 755`, services and timers from Days 19 and 21.

**The 3-2-1 rule:** three copies of anything that matters, on two kinds of storage, one of them somewhere else. This project makes the second copy, on the *same* server. That saves you from a mistake, but not from a fire. On a real server, add a line that sends the archive to another machine (`rsync`, Day 28).

## Steps

**Careful:** `restore.sh` replaces live data, and the clean-up deletes files. Only in the lab.

```bash
./lab start 22
./lab shell
```

1. `backup.sh`:
   - packs `/srv/duka/data` as `/var/backups/duka/duka-YYYY-MM-DD_HHMMSS.tar.gz`; make the folder if it's missing
   - writes to a name ending in `.part` first, checks it with `tar -t`, then renames it
   - keeps the newest 7 `duka-*.tar.gz` and deletes older ones, but **only after the new one is good**
   - prints the new file's path as the last line
   - if anything fails, ends with a non-zero code, and deletes no old backup
2. `restore.sh`: puts the backup named by the first argument back into `/srv/duka`. Files that were added to `data` after the backup must be gone afterwards. If the archive is damaged, or the argument is missing, fail and leave the live data exactly as it is. (Unpack it next door first, then swap.)
3. `duka-backup.service`: runs `/usr/local/bin/duka-backup` once.
4. `duka-backup.timer`: every night at 02:00, catching up if the server was off.
5. `install.sh`: `backup.sh` becomes `/usr/local/bin/duka-backup`, `restore.sh` becomes `/usr/local/bin/duka-restore`, both runnable; the units go in place; the timer is on.
6. `./lab test 22`

Both scripts run as root.

## The kata: How Old Is It?

The commonest backup failure is one that stopped months ago without a sound. In `kata.sh`, end with 0 and print `fresh` if there's a `duka-*.tar.gz` in the folder named by the first argument that's less than 26 hours old, otherwise print `stale` and end with 1. (`find FOLDER -name PATTERN -mmin -N` lists files changed less than N minutes ago.) Why 26, and not 24?

## When you're stuck

- **`tar: Removing leading '/' from member names`**: harmless, but it means you gave the full path. Use `-C`.
- **The restore keeps files that should be gone**: you unpacked on top of the live folder.
- **Old backups were deleted even though the new one failed**: the clean-up must come last, and `set -e` must be on.
- **`ls: cannot access`** on the first run: list the folder, then keep the matching names with `grep`, or use `find`.
- **The kata's 26**: the backup takes a few minutes, and not always the same number. An alarm at exactly 24 hours would ring for nothing.

## Sources

- [GNU tar manual](https://www.gnu.org/software/tar/manual/tar.html)
- [CISA: data backup options, with the 3-2-1 rule](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf)
