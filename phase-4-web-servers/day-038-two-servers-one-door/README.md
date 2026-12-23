# Day 38: Two Servers, One Door

## The brief

It's the end of the month, everyone's been paid, and one server can't keep up. You could buy a bigger one. Or add a second and put a **load balancer** in front: a machine that hands each visitor to whichever server is next. Then you can also repair one while the other works. The tool is **HAProxy**, and all it does is this.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 38`, and go in with `./lab shell lb-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```
defaults
    mode http
    timeout connect 3s
    timeout client  30s
    timeout server  30s
    option httplog
    log /dev/log local0

frontend shop                       # the side visitors see
    bind *:80
    default_backend webs

backend webs                        # the servers behind it
    balance roundrobin
    server web-01 web-01:8000 check
    server web-02 web-02:8000 check
```

- **`frontend`** is where visitors arrive, **`backend`** is a group of servers.
- **`balance`** is how to choose. `roundrobin` goes one after the other. `leastconn` picks the least busy one, which is better when some requests take long. `source` always sends the same address to the same server.
- **`check`**: try the server every 2 seconds, and stop using it when it doesn't answer. Tomorrow has better checks.
- **All three timeouts are needed.** Without them HAProxy warns you, and a visitor who vanishes can hold a connection for ever.
- `option forwardfor` adds the visitor's address in `X-Forwarded-For`, as Nginx did on Day 35.

```bash
haproxy -c -f haproxy.cfg            # check the settings
sudo systemctl reload haproxy
```

**What a load balancer changes for the app.** The next click may land on the other server. So nothing that matters may live in one server's memory or on its disk: not the basket, not the uploaded photo. In this lab each web server still has its *own* order list, and you'll see the numbers jump. Phase 5 gives them one database.

## Steps

```bash
./lab start 38
./lab shell lb-01
```

`web-01` and `web-02` run the shop on port 8000.

1. `haproxy.cfg`: the shop on port 80, both servers in turn, with checks, sensible timeouts and `forwardfor`. Keep a `global` section with `log /dev/log local0`, `user haproxy`, `group haproxy`, and `daemon`.
2. `install.sh`: check `/work/haproxy.cfg` **first**, and only then put it in place as `/etc/haproxy/haproxy.cfg`, make HAProxy run now and at every start-up, and reload it.
3. See it work: `for i in 1 2 3 4; do curl -sI http://localhost/ | grep -i served; done`
4. Stop one shop: in `./lab shell web-02`, run `sudo systemctl stop duka`. Ask again from `lb-01`.
5. `./lab test 38`

## The kata: The Bigger Sister

`web-01` is a machine twice as strong. In `kata.cfg`, write the same settings but with `web-01` getting two requests for each one that goes to `web-02`: `weight`.

## When you're stuck

- **`503 Service Unavailable`**: HAProxy sees no healthy server. `journalctl -u haproxy` says why each check failed.
- **`could not resolve address 'web-01'`**: HAProxy looks names up when it starts. If the name isn't there, it refuses to start.
- **`Missing LF on last line`**: end the file with Enter.
- **It worked by hand, and then the server restarted**: `enable`.

## Sources

- [HAProxy 3.2: configuration manual](https://docs.haproxy.org/3.2/configuration.html)
- [HAProxy 3.2: starter guide](https://docs.haproxy.org/3.2/intro.html)
