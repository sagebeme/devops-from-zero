# Day 37: A Certificate That Renews Itself

## The brief

Yesterday nobody trusted your certificate but you. **Let's Encrypt** is a certificate authority that every browser trusts, that costs nothing, and that has no office to visit: a program asks, a program checks, a program signs. The check is simple. "If you really run shop.duka.test, put this file on it." Then it looks.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 37`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

The conversation between your server and the CA is called **ACME**, and the program on your side is **Certbot**.

```bash
sudo certbot certonly --webroot -w /srv/duka/site -d shop.duka.test \
  --non-interactive --agree-tos -m admin@duka.test
```

- `--webroot -w FOLDER`: Certbot puts the proof in `FOLDER/.well-known/acme-challenge/`, and the CA fetches it over **port 80**. That's why port 80 stays open even on an HTTPS site.
- The results are in `/etc/letsencrypt/live/NAME/`: `fullchain.pem` (the certificate and the one that signed it) and `privkey.pem` (the secret). They're links, so the paths stay the same after each renewal.
- **Nginx reads the certificate when it starts or reloads.** After a renewal it must be told. That's a **deploy hook**: a command that runs only when a certificate really was renewed. Any script in `/etc/letsencrypt/renewal-hooks/deploy/` runs then.

```bash
sudo certbot certificates                 # what have I got, until when?
sudo certbot renew                        # renew whatever is due
sudo certbot renew --dry-run              # rehearse with the CA's test server
systemctl list-timers certbot.timer       # Ubuntu runs "renew" twice a day
```

**Why it must be automatic.** These certificates are getting shorter. They last 90 days today, 64 days from 10 February 2027, and 45 days from 16 February 2028. Nobody can renew by hand every few weeks for ever.

**This lab uses a practice CA.** `acme-01` runs **Pebble**, made by Let's Encrypt for testing. You talk to it by adding `--server https://acme-01:14000/dir`. The rest is the same as for real.

> **Not tested here:** a certificate from the real Let's Encrypt. That needs a name you own (a paid domain, or a free subdomain) that points to a server the internet can reach. Then: leave out `--server`, use your real name and email, and try `--dry-run` first, because the real one limits how often you may ask.

## Steps

```bash
./lab start 37
./lab shell web-01
```

1. `0-http.conf`: port 80 for `shop.duka.test`. Requests under `/.well-known/acme-challenge/` are served from `/srv/duka/site`; everything else goes to `https` with a 301.
2. `1-get-cert.sh`: get the certificate with the command above and the practice `--server`.
3. `2-https.conf`: port 443 for `shop.duka.test`, serving `/srv/duka/site` with that certificate.
4. `3-reload-nginx.sh`: a deploy hook. It checks Nginx's settings, and reloads only if they're right.
5. `4-install.sh`: do it all, in an order that works. Nginx refuses to start with a certificate that isn't there yet! So: HTTP first, then the certificate, then HTTPS, the hook (mode `755`), and `certbot.timer` turned on.
6. `./lab test 37`

## The kata: Did the Hook Run?

In `kata.sh`, force a renewal and print `renewed` if the certificate's serial number changed, `same` if not. Use `certbot renew --force-renewal --no-random-sleep-on-renew` (without the second option, Certbot waits up to 8 minutes, so that the world's servers don't all call at once). **Never force renewals on a real server**: you'd hit the limits.

## When you're stuck

- **`Connection refused` or `Timeout during connect`** from the CA: port 80 must be reachable from outside: check the firewall, then DNS.
- **`404` for the challenge**: the `-w` folder and Nginx's `root` for that location aren't the same.
- **`too many certificates already issued`** (real CA only): you hit a limit. Wait, and practise with `--dry-run`.
- **The new certificate is on disk but browsers still show the old one**: the hook didn't run, or can't be executed.

## Sources

- [Let's Encrypt: how it works](https://letsencrypt.org/how-it-works/), [rate limits](https://letsencrypt.org/docs/rate-limits/), and [from 90 to 45 days](https://letsencrypt.org/2025/12/02/from-90-to-45.html)
- [Certbot user guide](https://eff-certbot.readthedocs.io/en/stable/using.html)
- [Pebble](https://github.com/letsencrypt/pebble)
- [RFC 8555: ACME](https://www.rfc-editor.org/rfc/rfc8555.html)
