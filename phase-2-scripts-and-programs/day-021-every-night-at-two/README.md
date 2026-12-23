# Day 21: Every Night at Two

## The brief

The price list has to be fetched every morning before the shop opens, and the old photos cleared on Sundays. You could set an alarm on your phone. Or the server could do it, every time, even on Christmas. Linux has two ways to run things on a schedule: **cron**, which is old and everywhere, and **systemd timers**, which are newer and easier to check on.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 21`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

**cron.** `crontab -e` opens your own list of jobs. Each line is five time fields and a command:

```
┌ minute (0-59)
│  ┌ hour (0-23)
│  │  ┌ day of the month (1-31)
│  │  │ ┌ month (1-12)
│  │  │ │ ┌ day of the week (0-7; 0 and 7 are Sunday)
30 6  * * *    /srv/duka/fetch-prices       every day at 06:30
*/15 * * * *   /srv/duka/check              every 15 minutes
0 2  * * 1-5   /srv/duka/report             02:00, Monday to Friday
```

- `crontab FILE` replaces your list with a file. `crontab -l` shows it.
- **cron starts your job with almost nothing**: a tiny `PATH`, no `.bashrc`, in your home folder. Use full paths. "It works when I run it but not from cron" is nearly always this.
- cron throws away the output unless mail is set up. Send it somewhere: `>> /var/log/duka/x.log 2>&1`.
- **`flock -n FILE COMMAND`** runs the command only if the last run has finished. Without it, a slow job started every minute piles up.

**systemd timers.** A timer is a second small file that starts a service with the same name:

```ini
# fetch-prices.timer                    # fetch-prices.service
[Timer]                                 [Service]
OnCalendar=*-*-* 06:30:00               Type=oneshot
Persistent=true                         ExecStart=/srv/duka/fetch-prices

[Install]
WantedBy=timers.target
```

- `Type=oneshot` is for a job that runs and ends.
- `Persistent=true`: if the server was off at 06:30, run it as soon as it's back.
- `systemctl list-timers` shows when each last ran and runs next. Output goes to the journal, and you can test with `sudo systemctl start fetch-prices.service`.
- `systemd-analyze calendar "Mon..Fri 02:00"` explains a time and shows the next run.
- **Which one?** Timers, on your own servers. cron, when you find it there already or need one quick line. **Times are in the server's own time zone**, usually UTC, three hours behind Nairobi. `timedatectl` shows it.

## Steps

```bash
./lab start 21
./lab shell
systemctl list-timers
```

1. `0-duka.crontab`, a crontab with three jobs, each with its full path:
   - `/srv/duka/fetch-prices` every day at 05:45
   - `/srv/duka/clear-photos` on Sundays at 23:00
   - `/srv/duka/check-stock` every 10 minutes, never two at once (use `/usr/bin/flock -n /tmp/check-stock.lock`)
2. `1-report.service`: runs `/srv/duka/report` once, as the user `amina`.
3. `1-report.timer`: starts it Monday to Saturday at 20:30, and catches up if the server was off.
4. `2-install.sh`: install both files as `duka-report.service` and `duka-report.timer`, and turn on the timer now and at every start-up. **Enable the timer, not the service.**
5. `./lab test 21`

## The kata: When Is That?

In `kata.txt`, write the answer after each `=`, as `HH:MM` or a whole number:

```
first_run_after_0907_for_*/20=     cron minutes "*/20 * * * *": first run after 09:07?
runs_per_day_for_0_*/6=            "0 */6 * * *": how many runs in a day?
runs_per_week_for_30_8_1-5=        "30 8 * * 1-5": how many runs in a week?
utc_time_for_0600_nairobi=         the server is on UTC. What time do you write for 06:00 in Nairobi?
```

## When you're stuck

- **`new crontab file is missing newline before EOF`**: end the last line with Enter.
- **The job runs far too often**: `* 23 * * 0` means every minute from 23:00 to 23:59. You want `0 23`.
- **`Unit duka-report.timer is not found`**: `daemon-reload`.
- **The timer is active but nothing happens**: is the service's name the same as the timer's?

## Sources

- [crontab(5)](https://man7.org/linux/man-pages/man5/crontab.5.html)
- [systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) and [systemd.time](https://www.freedesktop.org/software/systemd/man/latest/systemd.time.html)
