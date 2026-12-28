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

## Check an AI's script

Do this when your own `harden.sh` passes. At work you'll be handed scripts that an AI wrote, and somebody has to say whether they're safe to run. A free chat app is enough. With no AI at all, use the script further down. ([Learning with AI tools](../../WORKING-WITH-AI.md) has the rest of our advice.)

1. **Start fresh.** On your laptop, this throws your repaired servers away and makes new, unsafe ones:

   ```bash
   ./lab start 69
   ```

2. **Describe `web-01` to a chat app, in your own words.** Say that it runs Ubuntu 26.04, what listens on which port and for whom, what `sshd -T` says about passwords and root, who may log in and who may use `sudo`, and which files with secrets everyone can read. Say what must keep working: the shop on port 80, and Amina's login with her key. **Leave out** the secrets themselves, keys, passwords and real addresses. Then ask for one Bash script that makes it safe. Use a chat app, not a coding tool opened in this folder, which could read `solution/`.
3. **Read before you run.** Save the script as `starter/ai-harden.sh`. Above every command, write a comment: `safe`, `needs checking` or `dangerous`, and why. For each one that isn't `safe`, look it up, and write down how you'd undo it.
4. **Open two terminals**, and keep both open until the end:

   ```bash
   ./lab shell web-01         # the first: run the script here
   ./lab shell office-01      # the second: test the login from here
   ```

5. **Run it**, on `web-01`. Read what it prints, also the last line: did it get to the end?

   ```bash
   bash /work/ai-harden.sh
   ```

6. **Check it.** On `web-01`, your own audit should print nothing:

   ```bash
   sudo bash /work/audit.sh
   ```

   And on `office-01`, Amina should get in, and the shop should answer. The first time, SSH asks whether you trust the server: type `yes`.

   ```bash
   ssh -o ConnectTimeout=5 web-01 hostname
   curl -s -m 5 http://web-01/
   ```

7. **Write down what you found**, in two or three sentences. Which line was wrong, and did you mark it before you ran it? Was it the AI's mistake, or something you forgot to tell it?

**Locked out?** `./lab shell web-01` still works: it doesn't go through SSH or the firewall. It's your emergency console, the one you'd look for on a hosting company's website. Type `sudo ufw allow 22/tcp` in there, and try the login again. Or start over with `./lab reset`.

### No AI? Check this one

This script is a made-up example, not a real AI tool's answer. **It has four mistakes, put in on purpose.** Save it as `starter/ai-harden.sh`, and do steps 3 to 7. Find as many as you can before you run it.

```bash
#!/usr/bin/env bash
# Makes web-01 safe. Run it as Amina.
set -euo pipefail

echo "1. SSH: keys only, no root"
printf 'PasswordAuthentication no\nPermitRootLogin no\n' | sudo tee /etc/ssh/sshd_config.d/99-hardening.conf > /dev/null
sudo sshd -t
sudo systemctl reload ssh

echo "2. The file share on port 9000: off, also after a restart"
sudo systemctl disable --now file-share

echo "3. The old support account: gone"
sudo rm -f /etc/sudoers.d/90-support
if id support > /dev/null 2>&1; then sudo userdel --remove support; fi

echo "4. Secrets: only root may change these files"
sudo chmod 644 /etc/duka/duka.env /srv/old/backup.conf

echo "5. The firewall"
sudo ufw default deny incoming
sudo ufw --force enable
sudo ufw allow 80,443
sudo ufw allow 22/tcp

echo "Done. The server is safe."
```

<details>
<summary>The four mistakes (try first)</summary>

1. **`99-hardening.conf` comes too late.** The first file to mention a setting wins, and `10-support.conf` is earlier in the alphabet (Day 28). `sshd -t` finds nothing wrong, because there's no typing mistake. The audit still says `ssh-password` and `ssh-root`. A name like `00-hardening.conf` wins.
2. **`chmod 644` lets everyone read the secrets.** The comment is even true: only root may *change* the files. But the danger is reading, and that needs `600` (Day 4). The audit still says `secret`, twice.
3. **The firewall goes on before port 22 is allowed.** From that moment nobody new gets in. If all goes well, that lasts a second. Here it doesn't go well:
4. **`ufw allow 80,443` isn't a valid rule.** Two ports in one rule need `/tcp` (Day 29). ufw says `Must specify 'tcp' or 'udp' with multiple ports`, and `set -e` stops the script there. The line that allows port 22 never runs.

Together, 3 and 4 lock you out *and* close the shop. The order is what makes it dangerous: with port 22 first and `enable` last, the same typing mistake stops the script while the door is still open. Someone who was logged in over SSH already may notice nothing, because open sessions carry on. That's why you test a *new* login.

Repair all four in your copy, `./lab reset`, and run it again. Now the audit is silent, Amina gets in, and the shop is open.

</details>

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
