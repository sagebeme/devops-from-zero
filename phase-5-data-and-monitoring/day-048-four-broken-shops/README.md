# Day 48: Four Broken Shops

## The brief

Duka Letu has opened in four towns, each with its own small server. This morning all four are broken, each in its own way. The owner is on the phone. The temptation is to restart everything and hope. Don't: if it works afterwards, you won't know why, and it'll be back on Friday.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 48`, and go in with `./lab shell kisumu`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

No new tools today. You use the ones you have, in an order. **Follow the visitor's path and find the first step that fails:**

| Step | The question | How to ask |
|---|---|---|
| 1 | What exactly does a visitor see? | `curl -i -m 5 http://kisumu/` from *another* machine |
| 2 | Does the name lead to the right address? | `getent hosts kisumu` |
| 3 | Is the port open from outside? | `nc -zv -w 2 kisumu 80` |
| 4 | Is anything listening, and *what*? | `sudo ss -ltnp` |
| 5 | Is the service running? | `systemctl status nginx duka` |
| 6 | What does it say itself? | `journalctl -u duka -n 30`, `/var/log/nginx/error.log` |
| 7 | Does the next one behind it answer? | `curl -i http://127.0.0.1:8000/` |

And four rules that save hours:

- **Write down what you see before you change anything.** The status code already tells you a lot: *no answer*, `500`, and `502` have different causes.
- **What changed last?** Most faults follow a change. `ls -lt /etc/nginx/sites-available /etc/systemd/system | head`.
- **Change one thing, then look again.** If it didn't help, put it back.
- **Fix the cause, for good.** Will it still work after a restart?

## Steps

```bash
./lab start 48
./lab shell kisumu        # and nakuru, eldoret, thika
```

On each server Nginx listens on port 80 and passes visitors on to the shop (`duka.service`) on `127.0.0.1:8000`. That's how it *should* be.

1. For each town, find the cause. Then write `kisumu.sh`, `nakuru.sh`, `eldoret.sh` and `thika.sh`: the smallest repair that will last. Each runs on its own server. Try it, and `./lab reset 48` gives you a freshly broken one.
2. In `causes.txt`, write one word for each town: `address`, `firewall`, `permission` or `port`.
3. `./lab test 48`

## The kata: Which Step?

In `kata.sh`: the arguments are a host and a port. Print the first step that fails, and nothing else: `name` (the name leads nowhere), `port` (nothing answers there within 2 seconds), `http` (no proper reply, or a status of 500 and up), or `ok`. End with 0 only for `ok`.

## When you're stuck

- **It works on the server and not from outside**: something in between. What's in between?
- **The page isn't the shop's page**: then who is answering? `sudo ss -ltnp | grep :80`.
- **500**: the shop answered, and it's unhappy. It says why in its own log.
- **502**: Nginx answered, and couldn't reach the shop. Nginx says in *its* log which address it tried.

## Sources

- [Google SRE book: effective troubleshooting](https://sre.google/sre-book/effective-troubleshooting/)
- [Nginx: ngx_http_proxy_module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)
