# Day 42: Project: The Shop That Stays Open

## The brief

The owner signs the paper: Duka Letu goes live on three machines. One load balancer with the padlock, two web servers behind it. If a web server dies, customers shouldn't notice. And because you'll do this again for the next branch, it has to be **scripts and files**, not commands you remember.

```mermaid
flowchart LR
    visitor -- https --> lb-01
    lb-01 --> web-01
    lb-01 --> web-02
```

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 42`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

Phases 2, 3 and 4, all together:

| File | From |
|---|---|
| `duka.service`, `duka.env`, `web-nginx.conf`, `setup-web.sh` | Days 34, 35, 29 |
| `haproxy.cfg`, `setup-lb.sh` | Days 38, 39, 29 |
| `check.sh` | Days 26, 36 |

## Steps

```bash
./lab start 42
```

**On each web server** (`setup-web.sh`, run as Amina):

1. The app, installed as on Day 34, on `127.0.0.1:8000`, with version `1.0`. (Day 34's files are a good start.)
2. Nginx on port 80 in front of it, with the four proxy headers, refusing `/metrics`. Nginx must believe the load balancer about `X-Forwarded-Proto`, and pass on what it got: `$http_x_forwarded_proto`.
3. A firewall: SSH from anywhere, port 80 **only from the address in the first argument** (the load balancer), everything else refused.

**On the load balancer** (`setup-lb.sh`):

4. HTTPS on 443 with `/etc/haproxy/certs/duka.crt` and `duka.key`, which are there. Port 80 sends people to `https`.
5. Both web servers, port 80, with the real health check on `/readyz`: every 1 second, out after 2 failures, back after 2 successes. When a request can't reach a server, try another: `option redispatch` and `retries 2`.
6. A firewall: 22, 80 and 443.

**The proof** (`check.sh`, on the load balancer):

7. Ask `https://duka.test/` 20 times (`--cacert`, and `--resolve` to 127.0.0.1). Print `web-01: N`, `web-02: N`, `failed: N`. End with 1 if any failed.

Both setup scripts must be safe to run twice. Then `./lab test 42`.

By hand, in this order: `bash /work/setup-web.sh LB_ADDRESS` on both web servers, `bash /work/setup-lb.sh` on `lb-01`, `bash /work/check.sh`. Then stop a web server's app and check again. And open the shop in your browser at `https://` and the load balancer's address. It will warn you, because the certificate is a practice one.

**One thing isn't solved.** Place an order, then ask for the orders a few times: the answer jumps, because each server has its own list. That's the first job of Phase 5.

## The kata: One Page for the Next Person

You're away on Saturday. In `RUNBOOK.md`, write one page for whoever isn't. Four headings: `## What runs where`, `## Is it healthy?`, `## A web server is down`, `## Undo`. Under each, at least one command in a code block, that works as written.

## When you're stuck

- **`503` for everything**: health checks fail. From `lb-01`: `curl -i http://web-01/readyz`. A time-out is the firewall, a 502 is the app, a 404 is Nginx.
- **`setup-web.sh` hangs at the firewall**: `ufw enable` asks a question. `--force`.
- **It works once and fails on the second run**: `useradd` and `ln` complain about what's already there.
- **A few requests fail in the second a server dies**: HAProxy needs up to 2 seconds to notice. `redispatch` saves most of them. Perfect needs more machinery than a shop this size.

## Sources

Built from Days 26 to 40; see those days.
