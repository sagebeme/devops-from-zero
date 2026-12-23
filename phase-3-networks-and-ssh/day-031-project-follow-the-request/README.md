# Day 31: Project: Follow the Request

## The brief

"The site doesn't work" can mean the name is wrong, the machine is off, the door is shut, or the program is broken. You'll write the tool you wish you'd had: it follows a request one step at a time and says **where** it stopped.

```
$ bash trace.sh http://shop.duka.test:8000/
Name: shop.duka.test
Address: 172.20.0.3
Port: 8000
Connects: yes
Status: 200
Served by: web-02
Verdict: ok
```

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 31`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

Everything in this phase. What happens when someone opens a page:

1. **Take the URL apart**: scheme, name, port, path. No port means 80 for `http` and 443 for `https`.
2. **Name to address** (Day 24): the hosts file, then DNS.
3. **Knock** (Day 23): is anyone behind that port? TCP's handshake (Day 25).
4. **With `https`**, agree on encryption. Phase 4 has that.
5. **Ask** (Day 26): `GET /path`. The server answers with a status, headers and a body.
6. The browser reads the page, finds pictures and styles in it, and does it all again for each.

Bash can take the URL apart with a pattern. The parts in brackets land in `BASH_REMATCH`:

```bash
if [[ $url =~ ^(https?)://([^/:]+)(:([0-9]+))?(/.*)?$ ]]; then
  name=${BASH_REMATCH[2]}
  port=${BASH_REMATCH[4]:-80}        # :- means "or this, if it's empty"
fi
```

## Steps

```bash
./lab start 31
./lab shell web-01
```

`shop.duka.test` is in the hosts file and leads to `web-02`, port 8000. Write `trace.sh`; the URL is the first argument. Print lines in the order above, and stop at the first problem:

| Problem | Print | Exit code |
|---|---|---|
| not an `http://` or `https://` URL | a message on standard error | 2 |
| the name isn't known | `Address: not found`, `Verdict: name problem` | 3 |
| nothing answers at the port in 3 seconds | `Connects: no`, `Verdict: connection problem` | 4 |
| the status is 500 or above | the lines as usual, then `Verdict: server problem` | 5 |
| the status is 400 to 499 | the lines as usual, then `Verdict: wrong address or no permission` | 6 |
| none of those | `Verdict: ok` | 0 |

`Served by` comes from the `X-Served-By` header. If it isn't there, print `Served by: unknown`. Then `./lab test 31`.

Get the good case working first. Then break things one at a time: a wrong name, port 81, the page `/broken`, the page `/nothing`.

## The kata: Put It in Order

In `kata.txt`, number these from 1 to 6, in the order they happen:

```
the browser draws the page=
DNS gives the address=
the server sends status 200=
you press Enter=
TCP's three-way handshake=
the browser sends GET /=
```

## When you're stuck

- **`Address:` shows several lines**: names can have more than one address. Take the first.
- **The header isn't found**: header names ignore capitals, and header lines end with `\r`. `tr -d '\r'` removes it. Or ask curl for it: `-w '%header{x-served-by}'`.
- **`set -e` ends your script at the first closed door**: failures are the normal business of this script. Handle each with `if`.
- **It feels like a lot**: write one function per step.

## Sources

- [RFC 3986: the parts of a URL](https://www.rfc-editor.org/rfc/rfc3986.html#section-3)
- [curl: --write-out](https://curl.se/docs/manpage.html#-w)
- [MDN: how browsers work](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work)
