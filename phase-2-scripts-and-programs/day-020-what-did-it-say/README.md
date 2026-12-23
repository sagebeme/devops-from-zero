# Day 20: What Did It Say?

## The brief

"The site was down last night." When? For how long? What did the program say just before? Services don't talk to a screen; they write to the **journal**, one searchable record of everything systemd looks after. Today you learn to ask it questions, to write to it from your own scripts, and to stop logs from filling the disk, which is one of the most common ways a server dies.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 20`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
journalctl -u duka-till                 # everything one service said
journalctl -u duka-till -n 20           # the last 20 lines
journalctl -u duka-till -f              # follow, live
journalctl --since "10 min ago"         # also: yesterday, "2026-12-23 08:00"
journalctl -p err                       # only errors and worse
journalctl -u duka-till -o cat          # just the message, without date and name
journalctl -b                           # since this start-up
journalctl --disk-usage
logger -t duka-backup -p user.err "backup failed"      # write a line yourself
```

- You need `sudo`, or to be in the group `adm`, to see every service's lines. `--no-pager` prints straight out rather than opening a reader; use it in scripts.
- **Priorities**, worst first: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`. `-p err` means `err` *and worse*.
- `-t` in `logger` is a **tag**, a name to search for later with `journalctl -t duka-backup`.

**Keeping logs small.** The journal limits itself; you can set the limit in a drop-in file under `/etc/systemd/journald.conf.d/`:

```ini
[Journal]
SystemMaxUse=500M
```

Programs that write their own files, like Nginx, need **logrotate**. It renames `access.log` to `access.log.1`, starts a new one, squeezes the old ones and deletes the oldest. A rule looks like this:

```
/var/log/shop/*.log {
    weekly
    rotate 8
    compress
    missingok
    notifempty
}
```

`rotate 8` keeps 8 old ones, `missingok` means "no file, no problem", and `notifempty` skips empty files. Files in `/etc/logrotate.d/` are run once a day. Test one without changing anything: `sudo logrotate -d FILE`. Force it now: `sudo logrotate -f FILE`.

## Steps

```bash
./lab start 20
./lab shell
sudo journalctl -u duka-till
```

1. `0-errors_only.sh`: print only the messages (no dates) that `duka-till` wrote at `err` or worse.
2. `1-how_many_starts.sh`: print how many times systemd has started `duka-till`. systemd itself writes `Started duka-till.service` lines about it. Count those.
3. `2-say_it.sh`: write its first argument to the journal with the tag `duka-shop` and the priority `warning`.
4. `3-duka.logrotate`: a rule for `/var/log/duka/*.log`: every day, keep 7 old ones, compressed, and don't complain if there are none.
5. `4-journal.conf`: a drop-in that keeps the journal under 200 MB.
6. `./lab test 20`

## The kata: The Last Words

In `kata.sh`, print the last message `duka-till` wrote *before* it last failed. systemd writes a line with `Failed with result` when that happens. Print only the program's own message, without the date. `grep -B 1 WORD` also prints one line before each match, but systemd writes a line of its own in between, so look carefully at what `journalctl -u duka-till -o cat` shows first.

## When you're stuck

- **`No journal files were opened due to insufficient permissions`**: `sudo`.
- **It opens a page and waits**: that's the reader, `less`. Add `--no-pager`.
- **logrotate says `insecure permissions`**: it refuses folders that others can write to. The file in `/etc/logrotate.d/` must belong to root and be `644`.

## Sources

- [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) and [journald.conf](https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html)
- [logrotate(8)](https://man7.org/linux/man-pages/man8/logrotate.8.html)
