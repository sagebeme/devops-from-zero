# Day 50: Project: The Outage

## The brief

Tuesday, 10:14. Every customer sees `503 Service Unavailable`. Two web servers, a load balancer, a database: everything built so that no single failure closes the shop, and it's closed. You have four servers, no hint, and a phone that won't stop. Find it, fix it, and then do the part that most people skip: write down what happened, so that it can't happen twice.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 50`, and go in with `./lab shell lb-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

The path: customer → `lb-01` (HAProxy, port 80) → `web-01` and `web-02` (the shop, port 8000) → `db-01` (MySQL, port 3306). Day 48's method, with more steps.

- **Two servers never break at the same second by chance.** If both are out, look for what they share.
- During an outage, **first stop the damage, then look for the deeper reason**. But save the evidence before you change things: `journalctl ... > /tmp/evidence.txt`.
- **Tell people**, early and every half hour: "The shop is down since 10:14. We're on it. Next news at 10:45."

Afterwards comes the **postmortem**: a report about what happened, for everyone. Its most important rule is that it's **blameless**. "Otieno broke the database" teaches nothing, except to hide mistakes. "One line in a settings file could close the shop, and nothing checked it" can be repaired. People make mistakes every day; ask why the *system* let a small one through.

A good postmortem has:

| Part | What's in it |
|---|---|
| Summary | Two sentences a shopkeeper understands |
| Impact | Who was affected, how long, how many orders |
| Timeline | Times and facts |
| Root cause | What went wrong, and why it could |
| What went well, what went badly | Both, honestly |
| Actions | What you'll change. **Each has an owner and a date**, or it's a wish |

## Steps

```bash
./lab start 50
./lab shell lb-01                       # then web-01, web-02, db-01
curl -i http://lb-01/
```

1. Find the cause. Take notes with times as you go: they're your timeline.
2. `fix.sh`: the repair, run on the server where the fault is. Somebody had a **good reason** for the change that broke things. Your repair must respect it: after it, only `web-01` and `web-02` may reach MySQL. It runs as Amina, and it must be safe to run twice.
3. `check-shop.sh`, run on `lb-01`: the check you wished you'd had. Print three lines, in this order, each ending in `ok` or `broken`, and end with 1 if any is broken:
   - `door`: `http://localhost/` gives a 200
   - `shops`: both `http://web-01:8000/healthz` and `http://web-02:8000/healthz` give a 200 (the program is alive)
   - `database`: at least one shop's `/readyz` gives a 200 (it can reach its data)

   With such a check, today would have taken two minutes: `shops ok`, `database broken`.
4. `POSTMORTEM.md`: fill it in, from your notes. No names of people. At least two actions, each like this: `- [ ] What will change (owner: ROLE, by: YYYY-MM-DD)`
5. `./lab test 50`

## The kata: Rewrite the Blame

Which of these sentences belong in a blameless postmortem? In `kata.txt`, write `yes` or `no` after each:

```
Someone was careless with the settings=
The change was made on the live server, because there was no other place to try it=
The night shift should have noticed=
No alert fired for 25 minutes, because only the processor was being watched=
Everyone will be more careful from now on=
A test now fails if MySQL can't be reached from the web servers=
```

## When you're stuck

- **HAProxy says 503**: it has no healthy server to send visitors to. Ask the web servers directly, as HAProxy does: `curl -i http://web-01:8000/readyz`.
- **The shop's log**: `journalctl -u duka -n 30` on a web server. The last line has a number: `110` or `111`? Day 43 said what they mean.
- **MySQL is running, and refuses?** On which address does it listen? `sudo ss -ltnp`. Which settings file won? `ls -lt /etc/mysql/mysql.conf.d/`.

## Sources

- [Google SRE book: postmortem culture](https://sre.google/sre-book/postmortem-culture/) and its [example](https://sre.google/sre-book/example-postmortem/)
- [Google SRE book: managing incidents](https://sre.google/sre-book/managing-incidents/)
