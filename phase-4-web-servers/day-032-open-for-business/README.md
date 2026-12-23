# Day 32: Open for Business

## The brief

Today Duka Letu gets a real website. Python's little server was fine for practice, but it's made for testing: one careless visitor can hold it up. **Nginx** (say "engine-x") is made for this. It runs a large part of the web, and it can serve thousands of people at once from a small machine.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 32`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

Nginx's settings are made of **directives** that end in `;` and **blocks** in `{ }`. One website is one `server` block:

```nginx
server {
    listen 80;                      # the port
    server_name duka.test;          # the name(s) visitors use
    root /srv/duka/site;            # the folder the files are in
    index index.html;               # the file for "/"

    location / {
        try_files $uri $uri/ =404;  # the file, or a folder with that name, or "not found"
    }
}
```

- With `root /srv/duka/site`, a request for `/photos/shop.txt` gives the file `/srv/duka/site/photos/shop.txt`.
- On Ubuntu, each site's file goes in `/etc/nginx/sites-available/`, and a link in `/etc/nginx/sites-enabled/` turns it on. Remove the link to turn it off: nothing is lost.

```bash
sudo nginx -t                    # check the settings. ALWAYS, before a reload
sudo systemctl reload nginx      # take new settings, without dropping anyone
sudo tail /var/log/nginx/error.log      # why something failed
```

- **`reload` and `restart` are different.** `restart` stops Nginx first. With a mistake in the settings, it stays stopped, and so does the shop. `reload` keeps the old settings if the new ones are wrong.
- Nginx answers as the user `www-data`. That user needs to read the files, and `x` on every folder on the way (Day 4).

## Steps

```bash
./lab start 32
./lab shell
ls /srv/duka/site /etc/nginx
```

1. `duka.conf`: a site on port 80 that serves `/srv/duka/site`, for the name `duka.test`. A page that isn't there must answer 404.
2. `install.sh`: put `/work/duka.conf` in `sites-available`, turn it on, check with `nginx -t`, make sure Nginx runs now and at every start-up, and reload it. Running it twice mustn't fail. If the check fails, stop before touching the running Nginx.
3. Look at it: `curl -i -H 'Host: duka.test' http://localhost/`. From your laptop, open the address that `./lab status` shows. (On Windows or a Mac, [use `curl` instead](../../README.md#how-a-day-works).)
4. Break it: remove a `;`, run `sudo nginx -t`, and read the message. It gives you the file and the line. (The line it names is often the one *after* the mistake.)
5. `./lab test 32`

## The kata: Who Answered?

Soon there'll be several servers, and you'll want to know which one answered. In `kata.conf`, write the same site with one more header on **every** answer, even the 404s: `X-Served-By`, with the server's own name. Nginx has the variable `$hostname`, and the directive is `add_header NAME VALUE always;`.

## When you're stuck

- **`403 Forbidden`**: `www-data` can't read the file or enter a folder on the way, or there's no `index.html`.
- **You see "Welcome to nginx!"**: another site is answering. Look in `sites-enabled`.
- **`bind() to 0.0.0.0:80 failed (98: Address already in use)`**: something else has the port. Day 23: `sudo ss -tlnp`.
- **`ln: File exists`** the second time: `ln -sf`.
- **The header is missing on 404**: `always`.

## Sources

- [Nginx: beginner's guide](https://nginx.org/en/docs/beginners_guide.html)
- [Nginx: core module](https://nginx.org/en/docs/http/ngx_http_core_module.html) and [headers module](https://nginx.org/en/docs/http/ngx_http_headers_module.html)
