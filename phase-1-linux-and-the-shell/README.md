# Phase 1: Linux and the shell

Your first server, and the small tools everything else is built from. Nothing here needs any earlier knowledge.

**You learn:** moving around, files, permissions, pipes, searching, variables, patterns, installing software.

**It ends with:** a report on who visited the shop, made from its web log.

## The days

| Day | The job | What it teaches |
|---|---|---|
| 1 | [Your First Server](day-001-your-first-server/README.md) | looking around: `pwd`, `ls`, `cd`, paths, hidden files |
| 2 | [Moving Day](day-002-moving-day/README.md) | make, copy, move and delete safely; globs; links |
| 3 | [Read the Manual](day-003-read-the-manual/README.md) | manual pages, `less`, `head`, `tail`, `Tab` and `Ctrl-C` |
| 4 | [Who Can Read This?](day-004-who-can-read-this/README.md) | users, groups and permissions; what 640 means |
| 5 | [Borrow the Keys](day-005-borrow-the-keys/README.md) | owners, root, `sudo`, and the damage they can do |
| 6 | [Pipes and Buckets](day-006-pipes-and-buckets/README.md) | output, errors, files and pipes |
| 7 | [Ask the Price List](day-007-ask-the-price-list/README.md) | `grep`, `cut`, `sort`, `uniq`, `wc`: search, sort and count |
| 8 | [Names for Things](day-008-names-for-things/README.md) | variables, quotes, `PATH`, environment and aliases |
| 9 | [Find the Pattern](day-009-find-the-pattern/README.md) | regular expressions with `grep` and `sed` |
| 10 | [Read the Visitors' Book](day-010-read-the-visitors-book/README.md) | reading a web log with `awk` |
| 11 | [The Software Shop](day-011-the-software-shop/README.md) | installing and updating with `apt`; when a release ends |
| 12 | [Project: Who Visited Duka Letu?](day-012-project-who-visited/README.md) | everything in Phase 1 on one web log |

## Working on it

```bash
./lab start 1      # the day's practice servers
./lab shell        # go in (exit brings you back)
./lab test 1       # check your work
./lab stop         # clear up
```

The first `./lab start` builds the practice server. That downloads about 460 MB and takes a few minutes, once.

How a day works, and how to set up your laptop, is in the [main README](../README.md).

## More to read

- [Linux Journey (the Grasshopper chapters)](https://labex.io/linuxjourney): short lessons, for a second explanation.
- [explainshell](https://explainshell.com/): paste a command and see what each part means.
