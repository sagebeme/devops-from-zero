# Day 29: Lock the Other Doors

## The brief

Day 23 showed you every open door on a server. Some must stay open, but only to *some* people: the shop's app on port 8000 should answer the load balancer, not the whole world. A **firewall** is a doorkeeper with a list. Ubuntu's friendly one is called **ufw**, "uncomplicated firewall".

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 29`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
sudo ufw allow 22/tcp                      # let SSH in. ALWAYS FIRST
sudo ufw default deny incoming             # refuse everything not on the list
sudo ufw default allow outgoing            # the server itself may go out
sudo ufw allow 80,443/tcp                  # two ports in one rule
sudo ufw allow from 10.0.0.5 to any port 8000 proto tcp      # only that machine
sudo ufw limit 22/tcp                      # allow, but block an address after 6 tries in 30 seconds
sudo ufw --force enable                    # turn it on (--force: don't ask)
sudo ufw status numbered                   # the list, with numbers
sudo ufw delete allow 8080/tcp             # take a rule away
```

- **Order matters: the first rule that fits wins**, from the top. A broad "allow" above a narrow "deny" makes the "deny" useless.
- A closed port on a ufw server doesn't say "refused"; it says nothing, and the visitor's program waits until it gives up. That's the difference you met on Day 23.
- **Least access:** start by refusing everything, then open only what someone needs.
- **Docker goes around ufw.** A container started with `-p 3306:3306` can be reached from outside even if ufw says no, because Docker writes its own rules lower down. Use `-p 127.0.0.1:3306:3306` when only this machine needs it.
- Cloud companies have a second firewall of their own ("security groups") outside your server. Use both.

## Steps

**Careful: this is the lesson that locks people out.** If you turn on a firewall that refuses everything before you've allowed port 22, your own SSH session is the first casualty. Allow SSH first, then enable. Always in that order.

```bash
./lab start 29
./lab shell web-01
```

`web-01` is the shop, `lb-01` the load balancer, `web-02` just another machine.

1. `0-firewall.sh`: SSH, 80 and 443 open to everyone, everything else incoming refused, outgoing allowed, firewall on. Rules in a safe order.
2. `1-only_from.sh`: the first argument is an address. Allow it, and only it, to reach TCP port 8000.
3. `2-close_it.sh`: someone left port 9999 open "just for a test". Remove that rule: `9999/tcp`.
4. `3-slow_down.sh`: limit how often one address can connect to SSH.
5. `./lab test 29`

## The kata: The Door List

In `kata.sh`, print the ports that are open to *anyone* over IPv4, one per line, sorted by number, from `sudo ufw status`. Its lines look like `80,443/tcp    ALLOW    Anywhere`. Skip the `(v6)` ones, and rules for one address only. Print `80,443` as two lines.

## When you're stuck

- **`ERROR: problem running iptables`**: you're not using `sudo`, or you're on your own laptop inside a container without permission. The lab's servers have it.
- **Everyone can reach 8000**: there's an older, broader rule. `sudo ufw status numbered`.
- **You can't get in any more** (in the lab): `./lab reset`. On a real server: the emergency console, then `ufw disable`.
- **`Skipping adding existing rule`**: harmless.

## Sources

- [ufw(8), Ubuntu manual](https://manpages.ubuntu.com/manpages/noble/en/man8/ufw.8.html)
- [Ubuntu Server: firewall](https://documentation.ubuntu.com/server/how-to/security/firewalls/)
- [Docker: packet filtering and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/)
