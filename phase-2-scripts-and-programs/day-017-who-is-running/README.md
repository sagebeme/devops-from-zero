# Day 17: Who's Running?

## The brief

The server feels slow. Something is using it, but what? A program that's running is called a **process**, and a quiet server has dozens. Today you learn to list them, find the greedy one, and start something in the background so you can keep working.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 17`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
ps aux                          # every process: owner, PID, %CPU, %MEM, command
ps aux --sort=-%cpu | head      # the hungriest first
ps -o pid,ppid,etime,cmd -p 42  # just these columns, just process 42
pgrep -a till                   # processes whose name contains "till", with their commands
pgrep -f 'sync --all'           # -f: search the whole command, not just the name
top                             # live view. q quits, P sorts by CPU, M by memory
pstree -p                       # who started whom
```

- Each process has a number, its **PID**. It was started by another process, its parent (**PPID**). Follow the parents up and you reach process 1, systemd.
- **`STAT`** in `ps`: `R` running, `S` sleeping (waiting, which is what most do), `D` stuck waiting for the disk, `Z` a **zombie**: finished, but its parent hasn't collected the result. A few zombies are harmless.
- **Load average** (`uptime`): how many processes want to run, averaged over 1, 5 and 15 minutes. Compare it with your number of processor cores (`nproc`). A load of 4 on 4 cores is busy but fine; 12 means a queue.
- **Memory:** in `free -h`, look at **available**, not "free". Linux uses spare memory to speed up files and gives it back when needed.

```bash
./long-job &          # start it in the background
echo $!               # the PID of the last background command
jobs                  # what this terminal has in the background
fg                    # bring it back to the front. Ctrl-Z pauses; bg continues it behind
nohup ./job > job.log 2>&1 &      # keep going after you log out
wait                  # in a script: pause until the background jobs finish
```

For something that must *always* run, don't use `nohup`. Day 19 has the right tool.

## Steps

```bash
./lab start 17
./lab shell
ps aux
```

1. `0-find_the_till.sh`: print only the PID of the process called `till-sync`.
2. `1-greediest.sh`: print only the PID of the process using the most CPU. In `ps`, `-e` means every process, `-o pid=` means only the PID with no heading, and `--sort=-%cpu` puts the hungriest first.
3. `2-who_started_it.sh`: print the *name* of the parent of the process whose PID is the first argument. (`-o ppid=` gives the parent's PID, `-o comm=` a name.)
4. `3-in_the_background.sh`: start `/srv/duka/count-stock` in the background, save its PID in `~/count.pid`, and end straight away without waiting. Send its output to `~/count.log`.
5. `4-all_at_once.sh`: `/srv/duka/check-shelf` takes a second for each shelf. Run it for `a`, `b`, `c` and `d` at the same time, wait for all four, then print `done`.
6. `./lab test 17`

## The kata: Head Count

In `kata.sh`, print how many processes each user has, like `root 5`, most first. If two are equal, sort by name.

## When you're stuck

- **`pgrep` prints several numbers**: `-x` matches the exact name.
- **A script of your own shows up as `bash`**: with `#!/usr/bin/env bash`, the last program started is `bash`, so that's the process's name. Find it with `pgrep -f`, which searches the whole command.
- **The greediest process is `ps` itself**: sometimes true for a moment. In this lab one process is much greedier.
- **`error: improper list`** in task 3: `ps` puts spaces in front of the number to line it up, and then won't accept them back. Remove them with `| tr -d ' '`.
- **`3-in_the_background.sh` hangs in the test**: the output wasn't sent to a file, so the job still holds the screen.
- **`4-all_at_once.sh` takes 4 seconds**: no `&` inside the loop.

## Sources

- [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html) and [proc_loadavg(5)](https://man7.org/linux/man-pages/man5/proc_loadavg.5.html)
- [Bash manual: job control](https://www.gnu.org/software/bash/manual/bash.html#Job-Control)
