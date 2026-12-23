# Day 24: What's Your Name?

## The brief

Nobody types `172.20.0.3` to buy sugar. They type a name, and something has to turn it into an address before anything else can happen. That something is **DNS**, the internet's phone book. When it breaks, *everything* looks broken, which is why there's an old joke among administrators: "It's always DNS."

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 24`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

When you ask for a name, your machine looks in this order:

1. its own small list, the file `/etc/hosts`;
2. a DNS server, whose address is in `/etc/resolv.conf`. That server asks others if it doesn't know, and remembers the answer for a while.

```bash
getent hosts web-02            # what will programs on THIS machine get? (list first, then DNS)
dig +short web-02              # ask DNS only, short answer
dig web-02                     # the whole answer
dig +short MX gmail.com        # ask for another kind of record
dig @1.1.1.1 example.com       # ask one particular DNS server
```

A name can have several **records**:

| Type | Says | Example |
|---|---|---|
| `A` | the name's IPv4 address | `shop A 203.0.113.10` |
| `AAAA` | its IPv6 address | |
| `CNAME` | "I'm another name for…" | `www CNAME dukaletu.example.` |
| `MX` | where its email goes | `@ MX 10 mail.dukaletu.example.` |
| `TXT` | any text, often to prove you own the name | |

- **TTL** ("time to live") is how many seconds others may remember an answer. Before moving a site, lower it to 300. If it was 86400, some visitors keep going to the old address for a day.
- All the records of one name live in a **zone file**. In it, `@` means the name itself, and a full name **must end with a dot**. Without the dot, the zone's name is added again, and you get `mail.dukaletu.example.dukaletu.example`.
- `/etc/hosts` is handy for testing a site before its DNS exists. It only fools your own machine.
- Names ending in `.example` and `.test` are reserved for practice. They'll never belong to anyone.

## Steps

```bash
./lab start 24
./lab shell web-01
cat /etc/hosts /etc/resolv.conf
```

1. `0-ask_dns.sh`: print the IPv4 address DNS gives for the name in the first argument, and nothing else.
2. `1-add_name.sh`: arguments are an address and a name. Add them as a line to `/etc/hosts`, unless the name is already there. Running it twice must leave one line. Keep everything else in the file. (Day 6 showed how to add to a file that belongs to root.)
3. `2-same_answer.sh`: the first argument is a name. Print `same` if DNS and this machine (`getent`) give the same address, `different` if not. This is the first check when "it works on my machine".
4. `3-dukaletu.zone`: finish the zone file for `dukaletu.example`: the name itself is at `203.0.113.10`; `www` is another name for it; email goes to `mail.dukaletu.example` with priority 10; and `mail` is at `203.0.113.20`. Check it with `named-checkzone dukaletu.example /work/3-dukaletu.zone`.
5. `./lab test 24`

## The kata: Every Kind

In `kata.sh`, print the *kinds* of record in the zone file named by the first argument, each once, sorted: `A`, `CNAME`, `MX`, `NS`, `SOA`. `named-checkzone -q -D NAME FILE` prints the zone tidied up, with one record per line and the kind in column 4.

## When you're stuck

- **`dig` finds it and `ping` doesn't, or the reverse**: look in `/etc/hosts`. `dig` ignores that file.
- **You changed a record and nothing happened**: someone still remembers the old answer. Wait for the TTL, or ask another server with `@`.
- **`sed -i` fails on `/etc/hosts` with "Device or resource busy"**: Docker looks after that file in the lab, so it can be written to but not replaced. Use `tee -a`. On a real server, both work.
- **`named-checkzone` says `has no address records`**: a missing dot at the end of `mail.dukaletu.example.`

## Sources

- [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html): DNS concepts
- [RFC 2606: names reserved for examples](https://www.rfc-editor.org/rfc/rfc2606.html)
- [BIND 9 documentation](https://bind9.readthedocs.io/en/stable/)
