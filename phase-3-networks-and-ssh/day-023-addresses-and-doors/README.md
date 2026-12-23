# Day 23: Addresses and Doors

## The brief

Duka Letu now has a second server, and the two need to talk. "It's running, but I can't reach it" is the sentence you'll hear most in this job. To answer it you need two ideas: a machine has an **address**, like a building, and many numbered **ports**, like doors. A program waits behind a door. If nobody is behind it, knocking gets you nowhere.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 23`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
ip -br addr                    # this machine's addresses, in brief
ip route                       # where it sends things. "default" is the way out
ping -c 3 web-02               # is that machine there? -c 3: three tries
sudo ss -tlnp                  # which doors are open here, and who's behind them
nc -z -w 2 web-02 22           # can I reach that door? No output; look at the exit code
```

- An **IP address** looks like `172.20.0.3`. In `172.20.0.3/16`, the `/16` says how much of it names the street (the **network**); the rest names the house.
- **Private addresses** start with `10.`, `192.168.`, or `172.16.` to `172.31.`. They work inside one network only. Your router swaps them for its public address when you go out to the internet.
- **`127.0.0.1`, called `localhost`,** always means "this very machine".
- **Ports** go from 1 to 65535. Common ones: 22 SSH, 80 web, 443 secure web, 53 names, 3306 MySQL. Those below 1024 normally need root.
- In `ss`: `-t` TCP, `-l` listening, `-n` numbers and not names, `-p` the program (needs `sudo`).
- **The part before the port matters most:**

| `ss` shows | Who can knock |
|---|---|
| `127.0.0.1:3306` | only programs on this same server |
| `0.0.0.0:80` or `*:80` | anyone who can reach the server |
| `[::]:80` | the same, for IPv6, the newer and longer kind of address |

A database that listens on `0.0.0.0` by accident is how many shops get robbed.

## Steps

```bash
./lab start 23
./lab shell web-01
```

There are two servers. `ping web-02` works from `web-01`.

1. `0-my_address.sh`: print this server's IPv4 address on `eth0`, without the `/16`. (`ip -4 -br addr show eth0`, then `awk` and `cut`.)
2. `1-who_is_behind.sh`: print the name of the program listening on the TCP port given as the first argument. `sudo ss -tlnpH "sport = :22"` shows one port without a heading. The name is the part in quotes.
3. `2-open_to_all.sh`: print the port numbers that anyone on the network can reach over IPv4 (listening on `0.0.0.0` or `*`), sorted by number, each once.
4. `3-knock.sh`: arguments are a host and a port. Print `open` or `closed`. Give up after 2 seconds.
5. `./lab test 23`

## The kata: Same Street?

In `kata.sh`, two IPv4 addresses are the arguments. On a `/24` network, the first three numbers name the street. Print `same` if they're on the same `/24` network and `different` if not. `${1%.*}` removes the last dot and everything after it.

## When you're stuck

- **`ss` shows no program names**: `sudo`.
- **`Connection refused` or `timed out`?** Refused means the machine answered "nobody's behind that door": the program isn't running, or listens on `127.0.0.1`. A time-out means no answer at all: a wrong address, or a firewall dropping you. That difference saves hours.
- **`ping` works but the site doesn't**: ping checks the building, not the door.
- **Port 41001 is missing from task 3**: did you filter for `0.0.0.0` only, and is it listening on `*`?

## Sources

- [ip(8)](https://man7.org/linux/man-pages/man8/ip.8.html) and [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html)
- [IANA: port numbers](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml)
- [RFC 1918: private addresses](https://www.rfc-editor.org/rfc/rfc1918.html)
