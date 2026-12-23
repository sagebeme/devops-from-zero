# Phase 2: Scripts and running programs

From typing commands to writing them down, and from programs you watch to programs the server looks after.

**You learn:** scripts, conditions, loops, safe failure, processes, signals, services, logs, timers.

**It ends with:** a backup that runs itself every night.

## The days

| Day | The job | What it teaches |
|---|---|---|
| 13 | [Your First Real Script](day-013-your-first-real-script/README.md) | the first line, exit codes, ShellCheck, Windows line endings |
| 14 | [It Depends](day-014-it-depends/README.md) | `if`, `[[ ]]`, `case`, usage messages |
| 15 | [Again and Again](day-015-again-and-again/README.md) | `for`, `while`, reading a file line by line, waiting with a limit |
| 16 | [Stop When It Breaks](day-016-stop-when-it-breaks/README.md) | functions, `set -euo pipefail`, `trap`, swapping files in safely |
| 17 | [Who's Running?](day-017-who-is-running/README.md) | processes, `ps`, `top`, load and memory |
| 18 | [Please Stop](day-018-please-stop/README.md) | signals, stopping politely, PID files |
| 19 | [Always On](day-019-always-on/README.md) | systemd services, `start` and `enable` |
| 20 | [What Did It Say?](day-020-what-did-it-say/README.md) | `journalctl`, priorities, keeping logs small |
| 21 | [Every Night at Two](day-021-every-night-at-two/README.md) | cron, systemd timers, `flock` |
| 22 | [Project: The Backup That Runs Itself](day-022-project-the-backup/README.md) | a backup with a check, a clean-up and a timer |

## Working on it

```bash
./lab start 13      # the day's practice servers
./lab shell        # go in (exit brings you back)
./lab test 13       # check your work
./lab stop         # clear up
```

From Day 19 on the servers run systemd, like a real one. `./lab start` waits until it's ready.

How a day works, and how to set up your laptop, is in the [main README](../README.md).

## More to read

- [ShellCheck's wiki](https://www.shellcheck.net/wiki/): each warning explained, with the right way beside it.
- [Google's shell style guide](https://google.github.io/styleguide/shellguide.html): how professionals keep scripts readable.
