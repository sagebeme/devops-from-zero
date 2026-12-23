# Phase 3: Networks and SSH

How machines find each other, talk, and decide who may come in.

**You learn:** addresses, ports, DNS, TCP, HTTP, SSH, firewalls.

**It ends with:** one web page request, followed from start to finish.

## The days

| Day | The job | What it teaches |
|---|---|---|
| 23 | [Addresses and Doors](day-023-addresses-and-doors/README.md) | IP addresses, ports, `ip`, `ss`, who listens where |
| 24 | [What's Your Name?](day-024-what-is-your-name/README.md) | DNS, records, `dig`, `/etc/hosts` |
| 25 | [How Data Travels](day-025-how-data-travels/README.md) | layers, TCP, UDP, handshakes, `nc` |
| 26 | [Talk to a Website](day-026-talk-to-a-website/README.md) | HTTP with `curl`: methods, headers, codes, JSON |
| 27 | [Keys, Not Passwords](day-027-keys-not-passwords/README.md) | SSH keys, passphrases, fingerprints |
| 28 | [A Safer Front Door](day-028-a-safer-front-door/README.md) | `scp`, `rsync`, tunnels, a safer SSH server |
| 29 | [Lock the Other Doors](day-029-lock-the-other-doors/README.md) | the `ufw` firewall, and not locking yourself out |
| 30 | [Watch the Wire](day-030-watch-the-wire/README.md) | `tcpdump`, and why passwords need encryption |
| 31 | [Project: Follow the Request](day-031-project-follow-the-request/README.md) | finding which step of a request is broken |

## Working on it

```bash
./lab start 23      # the day's practice servers
./lab shell        # go in (exit brings you back)
./lab test 23       # check your work
./lab stop         # clear up
```

Most days have two or three servers. `./lab shell NAME` goes to one of them. Day 29 is marked **Careful**: a firewall can lock you out of a real server.

How a day works, and how to set up your laptop, is in the [main README](../README.md).

## More to read

- [Beej's Guide to Networking Concepts](https://beej.us/guide/bgnet0/): friendly, free, and goes much deeper.
- [How DNS works](https://howdns.works/): a comic.
