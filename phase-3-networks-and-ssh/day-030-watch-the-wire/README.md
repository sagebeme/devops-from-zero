# Day 30: Watch the Wire

## The brief

Wanjiru logs in to the shop's old admin page over plain `http`. "It's fine," she says, "it asks for a password." Today you'll read that password straight off the network. Then you'll look at the other side: a log full of strangers guessing passwords, and how to pick out who's doing it.

**Only ever do this on machines and networks that are yours**, or where you have written permission. Listening to other people's traffic, or trying other people's doors, is a crime in most countries, Kenya included. Here it's your own lab, and the point is defence: once you've seen it, you'll never run a login page without encryption.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 30`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
sudo tcpdump -i any -n port 80                 # show packets to or from port 80, live. Ctrl-C to stop
sudo tcpdump -i any -n -c 20 -w web.pcap port 80     # save 20 packets in a file
tcpdump -n -r web.pcap                         # read the file
tcpdump -n -A -r web.pcap                      # -A: show what's inside, as text
sudo timeout 5 tcpdump -i any -w web.pcap port 80    # stop by itself after 5 seconds
```

- `-n` shows numbers, without looking up names. `-i any` listens on every network card. You can add conditions: `host 172.20.0.3 and port 80`, `not port 22`.
- **`Flags [S]`** in the output is a `SYN`, `[S.]` a `SYN-ACK`, `[.]` an `ACK`, `[P.]` data, `[F.]` goodbye. There's Day 25's handshake, for real.
- **Basic authentication** is the simplest web login. The browser sends `Authorization: Basic YW1pbm...`. That looks secret, but it's only **base64**, a way to write any data with letters. Anyone can turn it back: `base64 -d`. **Encoding isn't encryption.** There's no key.
- With HTTPS (Day 36) `tcpdump` still sees that the two machines are talking, but not what they say.

Failed SSH logins are in the journal, and look like this:

```
Failed password for root from 203.0.113.50 port 51234 ssh2
Failed password for invalid user oracle from 203.0.113.50 port 51240 ssh2
```

## Steps

```bash
./lab start 30
./lab shell web-01
```

Every second, someone logs in to the admin page on this server, over plain HTTP.

1. `0-listen.sh`: record port 80 for 4 seconds into `/tmp/web.pcap`, then end with code 0. (`timeout` ends with code 124 when it stops something. That's expected here, so handle it.)
2. `1-read_the_password.sh`: the first argument is a recording. Print the user name and password that were sent, like `name:password`, once.
3. `2-count_calls.sh`: the first argument is a recording. Print how many connections were *started*: packets with `SYN` and without `ACK`. The filter is `'tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn'`.
4. `3-who_is_guessing.sh`: the first argument is a log file. Print each address with 5 or more failed passwords, as `COUNT ADDRESS`, most first.
5. `./lab test 30`

Steps 2 and 3 need a recording, so run step 1 first and give them `/tmp/web.pcap`.

## The kata: What Do They Try?

In `kata.sh`, print the 3 user names tried most often in the log file (first argument), most first, alphabetical when equal, names only. Mind the two shapes of line above.

## When you're stuck

- **`tcpdump: Couldn't change ownership of savefile`** or `Permission denied`: write to `/tmp`, with `sudo`.
- **The recording is empty**: nothing happened during those seconds, or the filter is wrong. Watch live first.
- **`-A` shows the header, but with rubbish in front**: `grep -o` keeps just the part you want.
- **A real server shows thousands of guesses**: normal. With keys only (Day 28) they can't succeed. `fail2ban` can block the worst addresses automatically.

## Sources

- [tcpdump manual](https://www.tcpdump.org/manpages/tcpdump.1.html) and [pcap-filter](https://www.tcpdump.org/manpages/pcap-filter.7.html)
- [RFC 7617: Basic authentication](https://www.rfc-editor.org/rfc/rfc7617.html)
- [Kenya: Computer Misuse and Cybercrimes Act, 2018](https://new.kenyalaw.org/akn/ke/act/2018/5/eng@2022-12-31). This is the text up to November 2025. The page links to the newest one
