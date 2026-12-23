# Day 39: Are You Really Well?

## The brief

Last night `web-02`'s app was running and answering its port, but every page said "500". HAProxy's simple check knocked, the door opened, and it kept sending customers there. Ask a better question than "are you there?". Ask "can you serve a customer?" And since the load balancer is now the front door, the padlock belongs there too.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 39`, and go in with `./lab shell lb-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```
backend webs
    balance roundrobin
    option httpchk GET /readyz
    http-check expect status 200
    default-server check inter 2s fall 3 rise 2
    server web-01 web-01:8000
    server web-02 web-02:8000
```

- `option httpchk` asks for a real page. The shop's `/readyz` answers 200 only if the database works too.
- `inter 2s`: every 2 seconds. `fall 3`: out after 3 failures in a row. `rise 2`: back after 2 successes. A single slip shouldn't throw a server out.
- **Don't let the health page check too much.** If `/readyz` depends on something *all* servers share, one hiccup takes them all out at the same moment.

**HTTPS at the load balancer** ("TLS termination"): it opens the encryption, and speaks plain HTTP to the servers behind it. One certificate, one place to renew it. That's fine when the network behind is private.

```
frontend shop
    bind *:80
    bind *:443 ssl crt /etc/haproxy/certs/duka.pem alpn h2,http/1.1
    http-request redirect scheme https code 301 unless { ssl_fc }
    http-request set-header X-Forwarded-Proto https if { ssl_fc }
```

- HAProxy wants the certificate and the key **in one file**: `cat duka.crt duka.key > duka.pem`, mode `600`.
- `{ ssl_fc }` is a condition: "this visitor came over TLS".

**Looking inside:**

```
frontend stats
    bind 127.0.0.1:8404
    stats enable
    stats uri /
```

Only for this machine. Use an SSH tunnel (Day 28) to see it in your browser.

**The control line.** With `stats socket /run/haproxy/admin.sock mode 660 level admin` in `global`, you can give orders without a reload:

```bash
echo "show servers state" | sudo nc -U /run/haproxy/admin.sock
echo "set server webs/web-01 state drain" | sudo nc -U /run/haproxy/admin.sock     # finish what you have, take nothing new
echo "set server webs/web-01 state ready" | sudo nc -U /run/haproxy/admin.sock
```

## Steps

```bash
./lab start 39
./lab shell lb-01
```

A certificate and key for `duka.test` are in `/etc/haproxy/certs/`: `duka.crt` and `duka.key`. HAProxy isn't configured yet.

1. `haproxy.cfg`: everything above. The real health check, HTTPS on 443, plain visitors sent to `https`, the stats page on this machine only, and the control socket.
2. `install.sh`: make `/etc/haproxy/certs/duka.pem` (mode `600`), check the settings, put them in place, and start. The check needs `sudo`, because it reads the key.
3. Make a server sick, not dead: on `web-02`, `sudo touch /srv/duka/sick`. Its port still answers, but `/readyz` says 503. Watch HAProxy stop using it. `sudo rm` it, and it comes back.
4. `./lab test 39`

## The kata: Close for Repairs

In `kata.sh`, arguments are a server's name and `out` or `in`. With `out`, drain that server; with `in`, make it ready. Anything else: a usage message and code 2. This is how you update servers one at a time without a customer noticing.

## When you're stuck

- **`unable to load SSL certificate`** or `No Private Key found`: the `.pem` must hold both.
- **Every server is DOWN at once**: is the path right? `curl -i http://web-01:8000/readyz` from `lb-01`.
- **The browser says "too many redirects"**: the app also sends people to `https`, not knowing they're already on it. That's what `X-Forwarded-Proto` is for.
- **`Permission denied`** on the socket: `sudo`.

## Sources

- [HAProxy: health checks](https://docs.haproxy.org/3.2/configuration.html#4.2-option%20httpchk)
- [HAProxy 3.2: management guide, the socket commands](https://docs.haproxy.org/3.2/management.html#9.3)
