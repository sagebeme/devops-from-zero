# Day 70: Final Project: Soko Safi

## The brief

A letter has come. No steps this time, no hints about which file goes where. Only what a customer wants, as in real life.

> Dear Amina,
>
> we've heard what you did for Duka Letu. We're opening **Soko Safi**, a market with its own online shop, on the 1st. The program is the same as theirs. We have six empty servers, and nobody who knows about them.
>
> 1. Customers open `https://soko.test`. Whoever types `http://` is sent there. We have the certificate and its key: they're on `control-01` in `~/tls`. Please be careful with the key.
> 2. If one web server dies, no customer should notice.
> 3. No order may ever be lost by a restart. The program may do only what it needs in the database.
> 4. Every night at 2:00 the database is backed up. We've been told that a backup nobody has tried is no backup.
> 5. From outside, people reach only the front door. Not the web servers, not the database, not the monitoring.
> 6. We want to see how the shop is doing, and to have a rule that rings when it's down for a minute.
> 7. We'll keep your work in Git. There mustn't be a password in it that somebody could read.
> 8. If a server burns down, we want to put an empty one there and run **one** command.
> 9. New versions come on weekday afternoons, while people are buying. That mustn't show.
> 10. You won't be here for ever. Write down what the next person has to know.
>
> Kind regards,
> Soko Safi

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 70`, and go in with `./lab shell control-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

Everything. The servers: `control-01`, `lb-01`, `web-01`, `web-02`, `db-01`, `mon-01`.

| Wish | Where you did it before |
|---|---|
| 1 | Days 36 and 42 |
| 2, 9 | Days 38, 39 and 58 |
| 3 | Days 43 and 58 |
| 4 | Days 21, 22 and 44 |
| 5 | Days 29 and 58 |
| 6 | Days 46 and 47 |
| 7 | Day 54 |
| 8 | Day 58 |
| 10 | Day 42 |

Start with your own Day 58. Real work is mostly changing what's there already.

## Steps

```bash
./lab start 70
./lab shell control-01
```

The tests need these names:

- `build.sh` builds everything, from empty servers. The second time it changes nothing.
- `update.sh VERSION` brings a new version, one server at a time.
- On `db-01`: a systemd timer `shop-backup.timer`, whose service puts `shop-DATE.sql.gz` in `/var/backups/shop`, a folder only root can read. Before it's kept, the backup is **restored into a second database and compared**, which is then removed. Copies older than 14 days go.
- On `mon-01`: Prometheus as a service, listening on `127.0.0.1:9090`, visiting both web servers as the job `shop`, with a rule `ShopDown`.
- `RUNBOOK.md`: with the headings `The servers`, `Is it well?`, `Build a server again`, `A new version`, `Bring back a backup`, and `When it's down`. With commands somebody can copy at 3 a.m.

The folder `starter/` has the frame of one possible solution. You may arrange your own files differently, as long as those names stay. `schema.sql`, `ansible.cfg` and `inventory.yml` are given.

A good order: door and web servers with one plain page → database → secrets → backup → monitoring → update → runbook. Run it after each step. `./lab test 70` when you think it's done.

## The kata: Tell It

The most important skill for finding a job isn't in any test. Explain this project to somebody in three minutes: what it does, why there are two web servers, what happens when one dies, how you know that the backup works, and what you'd do better next time. Write down five sentences in `kata.txt`, at least 60 words. Then say them aloud. That's your answer to "Tell me about something you've built".

## When you're stuck

- **Everything at once is red**: go back to the last step that worked, and add one thing.
- **Prometheus gets no answer**: port 8000 on the web servers must be open for `mon-01` too, and for nobody else.
- **HAProxy wants certificate and key in one file**: Day 36. It's a secret, so `0600`, and nothing on the screen.
- **You don't know where to begin**: follow the request, from the customer to the database (Day 31). Build in that order.

## What now?

You started with `ls`. Now you build a shop that survives fires, and can explain it. Three ways to go on:

- **Do it for real.** Rent the smallest server, with a budget alert (Day 68), and put something of your own on it. Nothing teaches like real visitors.
- **Go deeper** where you had the most fun: networks, databases, Kubernetes, security.
- **Read what others do when things go wrong**: [danluu/post-mortems](https://github.com/danluu/post-mortems) is a long list of real ones.

## Sources

- [Google SRE books](https://sre.google/books/), free to read
- [HAProxy 3.2: configuration](https://docs.haproxy.org/3.2/configuration.html)
- [systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html)
- [roadmap.sh: DevOps](https://roadmap.sh/devops), a map of what else there is
