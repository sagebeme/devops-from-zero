# Phase 4: Web servers

The shop opens. First as one page, then as a real program, then on two servers behind one door.

**You learn:** Nginx, Gunicorn, HTTPS, load balancing, health checks, a first Python script.

**It ends with:** the shop on two servers, with HTTPS, surviving the loss of one.

## The days

| Day | The job | What it teaches |
|---|---|---|
| 32 | [Open for Business](day-032-open-for-business/README.md) | the first Nginx site, `nginx -t`, reload |
| 33 | [Many Shops, One Server](day-033-many-shops-one-server/README.md) | several sites, redirects, a friendly 404 page |
| 34 | [The Kitchen](day-034-the-kitchen/README.md) | a Python app with Gunicorn and systemd |
| 35 | [The Waiter](day-035-the-waiter/README.md) | Nginx as a reverse proxy, 502 and 504 |
| 36 | [The Padlock](day-036-the-padlock/README.md) | certificates, TLS, making your own |
| 37 | [A Certificate That Renews Itself](day-037-a-certificate-that-renews-itself/README.md) | Let's Encrypt with Certbot, against a practice server |
| 38 | [Two Servers, One Door](day-038-two-servers-one-door/README.md) | HAProxy, sharing visitors between two servers |
| 39 | [Are You Really Well?](day-039-are-you-really-well/README.md) | health checks, HTTPS at the load balancer, taking a server out |
| 40 | [What Breaks Everything?](day-040-what-breaks-everything/README.md) | drawing a system, single points of failure, availability |
| 41 | [A Robot Customer](day-041-a-robot-customer/README.md) | a Python script that tests the shop through its API |
| 42 | [Project: The Shop That Stays Open](day-042-project-the-shop-that-stays-open/README.md) | a whole system, tested by breaking it |

## Working on it

```bash
./lab start 32      # the day's practice servers
./lab shell        # go in (exit brings you back)
./lab test 32       # check your work
./lab stop         # clear up
```

Day 37 uses a practice certificate server on your laptop. A real certificate needs a domain name, so that part is marked **Not tested**.

How a day works, and how to set up your laptop, is in the [main README](../README.md).

## More to read

- [MDN: HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP): the reference everybody uses.
- [nginx: beginner's guide](https://nginx.org/en/docs/beginners_guide.html): from its makers.
