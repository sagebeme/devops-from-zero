# Day 33: Many Shops, One Server

## The brief

Duka Letu now has a blog. The old price page has moved, but customers still have the old link. And when someone mistypes an address they get a grey page saying `404 Not Found nginx`, which looks as if the shop burnt down. One Nginx can take care of all of it.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 33`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

**How Nginx picks a site.** Every request says which name it wants, in the `Host` header. Nginx compares it with each `server_name`. If none fits, it uses the `default_server` for that port, or simply the first one, which could be anybody's site.

```nginx
server {
    listen 80 default_server;       # for every name nobody else claims
    server_name _;
    return 444;                     # hang up without a word
}
```

**Redirects** send the visitor somewhere else. `301` means "moved for good", and browsers remember it for a long time. `302` means "for now".

```nginx
location = /old-prices {            # exactly this path
    return 301 /products/;
}
```

**How Nginx picks a location:**

| Write | Fits |
|---|---|
| `location = /x` | exactly `/x`. Wins at once |
| `location /x/` | everything that starts with `/x/`. The longest one wins |
| `location ~ \.jpg$` | a pattern (Day 9). Beats an ordinary start-of-path one |

**Your own error page:**

```nginx
error_page 404 /404.html;
location = /404.html { internal; }     # can't be opened directly
```

The visitor sees your page, and the status is still 404. That matters: with a 200, search engines would list your error page.

## Steps

```bash
./lab start 33
./lab shell
ls /srv/duka /srv/blog
```

Everything goes in `sites.conf`, with three `server` blocks on port 80:

1. `duka.test` and `www.duka.test` serve `/srv/duka`.
2. On it, `/old-prices` moves for good to `/products/`.
3. On it, missing pages show `/srv/duka/404.html`, with status 404.
4. `blog.duka.test` serves `/srv/blog`.
5. Any other name: hang up with 444.
6. `./lab test 33`

To try it in the lab:

```bash
sudo cp /work/sites.conf /etc/nginx/sites-enabled/ && sudo nginx -t && sudo systemctl restart nginx
curl -i -H 'Host: blog.duka.test' http://localhost/
```

## The kata: Pictures Don't Change

Every visit fetches the same logo again. In `kata.conf`, write a `duka.test` site that tells browsers to keep `.png` and `.jpg` files for 30 days, and everything else not at all. `expires 30d;` inside a pattern location sends the right header. Leave the header out elsewhere.

## When you're stuck

- **The wrong site answers**: `sudo nginx -T` prints all the settings Nginx really uses, from all files. Look for the name.
- **A redirect you've removed still happens in the browser**: it remembers 301s. Test with `curl`, or a private window.
- **`conflicting server name ... ignored`**: two blocks claim the same name.
- **`curl: (52) Empty reply from server`**: that's what 444 looks like. It worked.

## Sources

- [Nginx: how a request is processed](https://nginx.org/en/docs/http/request_processing.html)
- [Nginx: location](https://nginx.org/en/docs/http/ngx_http_core_module.html#location) and [error_page](https://nginx.org/en/docs/http/ngx_http_core_module.html#error_page)
