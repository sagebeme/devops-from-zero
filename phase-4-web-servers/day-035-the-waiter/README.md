# Day 35: The Waiter

## The brief

In a restaurant you don't walk into the kitchen. A waiter takes your order, passes it on, brings the food, and handles the small things (water, the bill) alone. Nginx is that waiter. It stands at the door, serves the pictures itself because it's very good at files, and passes everything else to the app. That's called a **reverse proxy**.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 35`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```nginx
upstream shop {
    server 127.0.0.1:8000;
}

server {
    listen 80;

    location /static/ {
        root /srv/duka;              # /static/logo.txt is /srv/duka/static/logo.txt
    }

    location / {
        proxy_pass http://shop;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 30s;
    }
}
```

- `upstream` names the app, so you can add more of them later.
- **Without those headers the app thinks every visitor is `127.0.0.1`**, because it only ever meets Nginx. The headers pass on the real name, address, and whether it came by `http` or `https`.
- **What Nginx's own errors tell you:**

| Status | Means | Look at |
|---|---|---|
| `502 Bad Gateway` | nobody answers at the app's port | is the app running? |
| `504 Gateway Timeout` | the app answered the door but took too long | why is it slow? |
| `413` | the visitor sent more than `client_max_body_size` allows | the limit |

- Some pages are for you, not for visitors. `/metrics` (Day 46) shows the shop's inner numbers, so refuse it at the door: `location = /metrics { return 403; }`.

## Steps

```bash
./lab start 35
./lab shell
curl http://127.0.0.1:8000/whoami     # the app shows the headers it got
```

A small practice app is on port 8000. `shop.conf`:

1. Everything goes to the app, with the four headers.
2. `/static/` comes from `/srv/duka/static`, straight from Nginx.
3. `/metrics` answers 403.
4. Visitors can send at most 1 MB: `client_max_body_size`.
5. The app gets 2 seconds to answer. After that: 504.
6. When the app is down or slow (502, 504), show `/srv/duka/static/sorry.html`, keeping the status.
7. `./lab test 35`

Then stop the app with `sudo systemctl stop kitchen` and visit the page. That's a 502 with your name on it.

## The kata: One at a Time, Please

A robot asks for a page fifty times a second. In `kata.conf`, write a site that passes everything to the app but lets each address make at most 5 requests a second, with a burst of 5 extra. Those over the limit get status `429`. The directives are `limit_req_zone` (outside the `server` block), `limit_req` with `nodelay`, and `limit_req_status`.

## When you're stuck

- **`502` although the app runs**: is it on the port and address you wrote? `/var/log/nginx/error.log` says what Nginx tried.
- **Static files answer 404**: with `root`, the whole path is added: `/static/x` looks for `ROOT/static/x`.
- **The sorry page doesn't show**: it needs a location that isn't passed to the app.
- **All visitors share one limit in the kata**: the key must be `$binary_remote_addr`.

## Sources

- [Nginx: proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)
- [Nginx: limiting requests](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html)
- [Gunicorn: deploying behind Nginx](https://gunicorn.org/deploy/)
