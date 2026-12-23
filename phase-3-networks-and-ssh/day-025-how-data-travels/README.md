# Day 25: How Data Travels

## The brief

A page from Duka Letu doesn't fly to the customer in one piece. It's cut into small **packets**, each with an address on it, sent over whatever roads are free, and put back together at the other end. Today you see how, because when something is slow or lost, you need to know *which part* of the trip to blame.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 25`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

**Layers.** Each layer does one job and trusts the one below:

| Layer | Its job | You'd see |
|---|---|---|
| Application | what the programs say to each other | HTTP, SSH, DNS |
| Transport | which program, and is anything missing? | TCP, UDP, ports |
| Internet | which machine, by which road | IP addresses |
| Link | the next hop on the cable or Wi-Fi | network cards, MAC addresses |

(Some books draw seven layers, the "OSI model". People still say "a layer 7 problem" for the application and "layer 4" for TCP.)

**TCP** is a phone call: connect first, then every piece is numbered, confirmed and sent again if it's lost. Web, SSH, databases. It starts with a **three-way handshake**: `SYN` ("can we talk?"), `SYN-ACK` ("yes, can you hear me?"), `ACK` ("yes").

**UDP** is a leaflet through the door: sent once, no reply expected. Quicker, and some get lost. DNS questions, voice calls, live video.

```bash
printf 'GET / HTTP/1.0\r\n\r\n' | nc -N web-02 8000     # speak HTTP by hand, over TCP
echo "milk is low" | nc -u -w 1 web-02 5140             # one UDP message
ss -tn                                                  # TCP connections open right now
traceroute -n example.com                               # the routers along the way
curl -s -o /dev/null -w '%{time_connect}\n' http://web-02:8000/      # seconds until connected
```

- `nc` ("netcat") connects to a port and sends what you type. `-N` hangs up when the input ends, `-u` uses UDP.
- `\r\n` is the Windows line ending from Day 13. HTTP really does use it.
- A connection in `ss` has a **state**. `ESTAB` is talking. `TIME-WAIT` has hung up and waits a minute in case of stragglers; hundreds of them are normal. `SYN-SENT` that never changes means nobody answers: think firewall.

## Steps

```bash
./lab start 25
./lab shell web-01
```

`web-02` runs a website on TCP 8000, and something that writes down UDP messages on port 5140.

1. `0-by_hand.sh`: get `http://web-02:8000/price` with `nc`, not `curl`: send the request line `GET /price HTTP/1.0`, then an empty line. Print the whole answer.
2. `1-leaflet.sh`: send the first argument as one UDP message to `web-02`, port 5140. End within 3 seconds.
3. `2-open_calls.sh`: print how many TCP connections are established *to* port 8000 from this server. In `ss`, the filter `state established` and `( dport = :8000 )` pick them, and `-H` drops the heading.
4. `3-layers.txt`: which layer? Write `application`, `transport`, `internet` or `link` after each `=`.
5. `./lab test 25`

## The kata: Where Did the Time Go?

In `kata.sh`, the first argument is a URL. Print two whole numbers of milliseconds: how long until connected, and how long waiting between connecting and the first byte of the answer: `connect 1 wait 503`. `curl` gives `%{time_connect}` and `%{time_starttransfer}` in seconds. A big first number means the network; a big second one means the program is slow.

## When you're stuck

- **`400 Bad Request`**, or nothing: check for `\r\n` twice at the end, and use `printf`, not `echo`.
- **The UDP message went out and nobody complained, though nobody was listening**: right. That's UDP.
- **`2-open_calls.sh` prints 1 too many**: the heading. Use `-H`.

## Sources

- [RFC 9293: TCP](https://www.rfc-editor.org/rfc/rfc9293.html), [RFC 768: UDP](https://www.rfc-editor.org/rfc/rfc768.html)
- [RFC 1122: the internet layers](https://www.rfc-editor.org/rfc/rfc1122.html)
- [curl: --write-out](https://curl.se/docs/manpage.html#-w)
