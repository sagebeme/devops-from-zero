# Day 18: Please Stop

## The brief

The label printer's program has frozen. The stock counter is fine, but you need it to stop so you can update it, and if you pull the plug halfway through it leaves a half-written file. There are two ways to stop a process: ask, and force. Good administrators ask first.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 18`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

A **signal** is a small message to a process.

| Signal | Number | Means | Can the program refuse? |
|---|---|---|---|
| `TERM` | 15 | please finish up and stop | yes, it can tidy up first |
| `INT` | 2 | what Ctrl-C sends | yes |
| `HUP` | 1 | often: read your settings again | yes |
| `KILL` | 9 | gone, now | **no**, and so it can't tidy up either |

```bash
kill 1234            # sends TERM. The name is misleading: it's a request
kill -KILL 1234      # force it
pkill -x till-sync   # by exact name
kill -0 1234         # sends nothing; only checks that the process exists
```

- **Ask, wait, then force.** `kill`, give it some seconds, and only then `kill -KILL`. systemd and Docker both do exactly this when they stop something.
- When a signal ends a program, its exit code is 128 plus the number: `143` is TERM, `137` is KILL. If a container died with 137, something forced it, often because the machine ran out of memory.
- A script can catch a signal with **`trap`**, which you met on Day 16:

```bash
trap 'echo "tidying up"; rm -f lock; exit 0' TERM INT
```

- **Bash waits for the current command before it runs a trap.** During `sleep 60` that's a long wait. `sleep 60 & wait $!` reacts at once, because `wait` can be interrupted.
- A **PID file** holds a program's PID so that others can find it. Check that the process still exists: after a crash the file lies, and the number may now belong to someone else.

## Steps

**Careful:** `kill` on the wrong PID stops the wrong program. Look with `ps -p PID` first.

```bash
./lab start 18
./lab shell
pgrep -a -f /srv/duka
```

1. `0-ask_nicely.sh`: ask the process named `stock-counter` to stop, so that it can tidy up.
2. `1-force_it.sh`: `label-printer` ignores requests. Force it.
3. `2-ask_then_force.sh`: the first argument is a PID. Ask it to stop. If it's still there after about 2 seconds, force it. Print `stopped` if asking worked, or `forced`.
4. `3-tidy_worker.sh`: a program of your own. Write your PID (`$$`) to `~/worker.pid`, then loop: add a line to `~/worker.log` twice a second. On `TERM`, remove the PID file, add the line `bye` to the log, and end with code 0.
5. `4-is_it_alive.sh`: the first argument is a PID file. Print `running` if the process in it exists, `not running` if it doesn't or the file is missing.
6. `./lab test 18`

## The kata: Reload

In `kata.sh`: read `~/message.txt` and print it, then keep waiting. Each time the script gets `HUP`, read the file again and print the new message. On `TERM`, end with code 0. This is how Nginx takes new settings without dropping a visitor.

## When you're stuck

- **`Operation not permitted`**: the process belongs to someone else. `sudo`.
- **`3-tidy_worker.sh` doesn't stop quickly**: your `sleep` isn't in the background with `wait`.
- **`kill -0` says no although it's running**: it also fails for other people's processes. Inside this lab, use it on your own, or check that the folder `/proc/PID` exists.
- **The kata ignores `HUP`**: did you start it with `nohup`? That tells a program to ignore `HUP`, and a script can't undo it.
- **The kata prints the message once and ends**: a signal interrupts `wait`, and then the script carries on. Put the waiting in a loop.

## Sources

- [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html)
- [Bash manual: signals](https://www.gnu.org/software/bash/manual/bash.html#Signals)
