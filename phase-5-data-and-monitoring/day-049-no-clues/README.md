# Day 49: No Clues

## The brief

Yesterday's servers at least complained. Today: a program that says only "Something went wrong", a website that works for you and fails for a crowd, and a disk that's full of nothing. When the logs don't help, you watch the program itself.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 49`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

**`strace`** shows every request a program makes to the kernel, the heart of Linux: open this file, connect to that address. The answers include the reason for a "no".

```bash
strace -f -e trace=file price-sync 2>&1 | tail       # only what has to do with files, last lines
strace -f -e trace=network COMMAND                   # only the network
sudo strace -p 1234                                  # a program that's already running
```

```
openat(AT_FDCWD, "/etc/duka/x", O_RDONLY) = -1 ENOENT (No such file or directory)
```

`-1` means it failed, and the word after it says why. **`ENOENT`**: doesn't exist. **`EACCES`**: not allowed. **`ECONNREFUSED`**: nobody listens there. **`EMFILE`**: too many open files. **Careful:** `strace` slows a program down a lot. On a busy live server, use it for seconds.

**A crowd.** `ab` (from the package `apache2-utils`) sends many requests at once:

```bash
ab -n 2000 -c 100 http://localhost/        # 2000 requests, 100 at a time
```

Look at `Failed requests` and `Non-2xx responses`. **Careful:** only against your own servers. Against someone else's it's an attack.

Every connection and every open file uses a **file descriptor**, a number the program holds it by. Each program may have only so many. When they run out, new visitors get errors. systemd sets that limit, in a **drop-in**: a small file that changes part of a service and leaves the original alone:

```ini
# /etc/systemd/system/nginx.service.d/limits.conf
[Service]
LimitNOFILE=4096
```

Afterwards `systemctl daemon-reload` and a restart. `grep files /proc/PID/limits` shows what a running program really has.

**A disk full of nothing.** `rm` removes a file's *name*. The content stays until the last program that has it open lets go. So `df` says "full", and `du` finds nothing. `sudo lsof +L1` lists the files that are open and have no name any more.

## Steps

```bash
./lab start 49
./lab shell
```

1. `1-price-sync.sh`: `price-sync` says `Something went wrong.` Find out why, without reading its code, and repair it. (Someone gave its settings file the wrong name.)
2. `2-crowd.conf` and `2-crowd.sh`: Nginx answers you and fails for 100 at once. `/var/log/nginx/error.log` has the reason. Raise the limit with a drop-in, and restart.
3. `3-ghost.sh`: a cleaning job deleted the log of `till.service` while the service was writing to it. Free the space, and leave the service running.
4. `./lab test 49`

## The kata: Ghost Hunter

In `kata.sh`, run as root: print one line `PID MEGABYTES COMMAND` for every open file that has no name any more and is larger than 1 MB, the largest first. Megabytes are whole numbers (1 MB = 1048576 bytes), rounded down.

## When you're stuck

- **`strace` prints pages of `ENOENT`**: normal. A program looks for its libraries in many places. What matters is usually the last one before it gives up.
- **The limit didn't change**: did you `daemon-reload` *and* restart? Nginx also has its own setting, `worker_connections`.
- **The space isn't free after `rm`**: that's the whole story. The program must close the file. Restarting it does that.
- **Next time**, empty a log with `truncate -s 0 FILE`, or let `logrotate` do it.

## Sources

- [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html) and [errno(3)](https://man7.org/linux/man-pages/man3/errno.3.html)
- [systemd.exec: process limits](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#Process%20Properties)
- [lsof(8)](https://man7.org/linux/man-pages/man8/lsof.8.html)
