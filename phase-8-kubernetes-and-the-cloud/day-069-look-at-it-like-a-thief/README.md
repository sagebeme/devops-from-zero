# Day 69: Look at It Like a Thief

## The brief

A second shop has bought a used server from someone, "already set up". Before it goes live, walk around it twice. The first time as a thief: where would you get in? The second time as the owner: what's being paid for, and isn't used?

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 69`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

Nothing new. This day gathers what you've learned about safety, in one list:

| Question | Where to look | From |
|---|---|---|
| Can someone guess a password over SSH? Can root log in? | `sudo sshd -T` | Day 28 |
| Is the firewall on? | `sudo ufw status` | Day 29 |
| What answers the whole world? | `sudo ss -ltnp` | Day 23 |
| Who can log in? Who may do anything? | `/etc/passwd`, `/etc/sudoers.d/` | Days 4, 5 |
| Which secrets can everyone read? | `find -perm -o=r` | Day 4 |
| Are the updates in? | `apt list --upgradable` | Day 11 |

- **Do the simple things first.** Most break-ins need no genius: a guessed password, an old hole that had an update for months, a key on GitHub.
- **Not every risk is worth the same.** Multiply how likely it is by how bad it would be, and begin at the top. It's fine to write "we accept this one, because ...". It's not fine not to know.
- **Check again.** A script that finds the problems today finds them next month too, when somebody has put them back.
- **Careful:** only ever check machines that belong to you, or whose owner has agreed in writing. The same commands on somebody else's server are a crime in most countries.

## Steps

```bash
./lab start 69
./lab shell web-01          # the used server. office-01 is your own machine
```

The shop on port 80 must stay open. The people who may log in are in `staff.txt`.

1. `audit.sh`, run as root on `web-01`: change nothing, print one line for each problem, in this order, and end with 1 if there's any:
   - `ssh-password`: SSH accepts passwords
   - `ssh-root`: root may log in (anything but `no`)
   - `firewall-off`
   - `port N`: a program other than on 22, 80 and 443 listens to the whole world (`0.0.0.0`, `*` or `[::]`), lowest first
   - `login NAME`: a user with a normal shell (`/bin/bash` or `/bin/sh`) who isn't in `staff.txt`, except `root`, by alphabet
   - `sudo NAME`: somebody who isn't in `staff.txt` may do everything without a password (`NAME ... NOPASSWD: ALL` in `/etc/sudoers.d/`)
   - `secret FILE`: a file under `/etc/duka` or `/srv` with `PASSWORD=`, `TOKEN=` or `SECRET=` in it that everyone may read, by alphabet
2. `harden.sh`: repair it all. Then `audit.sh` prints nothing, the shop is open, and Amina still gets in with her key. That last one matters most: check it from `office-01` before you close your own window.
3. `REVIEW.md`: a table of the three most important risks, before and after. For each: how likely (1-3), how bad (1-3), the product, and what you did. The highest number first.
4. `./lab test 69`

## The kata: Paying for Nothing

In `kata.sh`: the argument is a file like `usage.csv`: `name,kind,cpu,attached,age,kes` (average processor use in percent, what it's attached to, age in days, price per month). Print the names of what could go, in the file's order, and then `saves N a month`:

- a `server` with less than 5% processor
- a `disk` or an `address` that isn't attached to anything
- a `backup` older than 90 days

(Ask before you delete. An idle server may be the understudy from Day 45.)

## When you're stuck

- **`sshd -T` needs root**, and prints what's *really* in force, after all the files. Small letters.
- **SSH: the first file wins** (Day 28), so yours needs a name like `00-duka.conf`.
- **`ufw enable` and out you are**: 22 first.
- **The other port belongs to a service**: `systemctl status PID` says which.

## Sources

- [Ubuntu: security suggestions](https://documentation.ubuntu.com/server/explanation/security/security_suggestions/)
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) (free after signing up), the long version of today's list
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [FinOps Foundation: what is FinOps?](https://www.finops.org/introduction/what-is-finops/)
