# Day 36: The Padlock

## The brief

On Day 30 you read a password off the wire. Today you close that hole. **HTTPS** is HTTP inside an encrypted tunnel (the encryption is called **TLS**). It gives two things: nobody on the way can read or change what's sent, and the visitor knows they're talking to the real Duka Letu and not to a copy. The second part is what **certificates** are for.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 36`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

A **certificate** is an identity card for a website. It holds the site's name, its public key (Day 27's two halves again), and a signature by someone the browser already trusts, a **certificate authority** (CA). Browsers carry a list of about a hundred CAs. Today you'll be your own CA, so your browser won't trust you, but every step is the real one. Tomorrow a real one signs.

```bash
# 1. The CA: a key, and a certificate it signs for itself
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 365 \
  -keyout ca.key -out ca.crt -subj "/CN=Duka Practice CA"
# 2. The site: a key, and a request ("please sign this name")
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes \
  -keyout duka.key -out duka.csr -subj "/CN=duka.test" -addext "subjectAltName=DNS:duka.test,DNS:www.duka.test"
# 3. The CA signs it
openssl x509 -req -in duka.csr -CA ca.crt -CAkey ca.key -days 60 -copy_extensions copy -out duka.crt
# Look
openssl x509 -in duka.crt -noout -subject -enddate -ext subjectAltName
openssl verify -CAfile ca.crt duka.crt
```

- `-nodes` means "don't lock the key with a password", so that Nginx can start by itself.
- **The names that count are in `subjectAltName`.** Browsers ignore the old `CN`.
- **The `.key` file is the secret.** Mode `600`, owned by root, never in Git. The `.crt` is public.

```nginx
server {
    listen 80;
    server_name duka.test www.duka.test;
    return 301 https://$host$request_uri;       # plain visitors go to the padlock
}
server {
    listen 443 ssl;
    http2 on;
    server_name duka.test www.duka.test;
    ssl_certificate     /etc/nginx/tls/duka.crt;
    ssl_certificate_key /etc/nginx/tls/duka.key;
    add_header Strict-Transport-Security "max-age=86400" always;
    ...
}
```

- **`Strict-Transport-Security`** (HSTS) tells browsers "for this long, only ever use https with me". Start with a day. If you say a year and your HTTPS breaks, nobody can get in for a year.
- **Old versions of TLS are broken.** Ubuntu's Nginx allows only 1.2 and 1.3. Leave it so.

## Steps

```bash
./lab start 36
./lab shell
```

1. `make-cert.sh`: the first argument is a folder. Make `ca.key`, `ca.crt`, `duka.key` and `duka.crt` in it, for the names `duka.test` and `www.duka.test`, valid for 60 days. The keys get mode `600`.
2. `duka.conf`: port 80 sends everyone to the same page on `https`; port 443 serves `/srv/duka/site` with the certificate in `/etc/nginx/tls/`, and sends the HSTS header.
3. Try it. `curl` refuses a CA it doesn't know, unless you name it. Don't get used to `-k`, which switches all checking off.

```bash
bash /work/make-cert.sh ~/tls
sudo install -D -m 600 -t /etc/nginx/tls ~/tls/duka.key ~/tls/duka.crt
sudo cp /work/duka.conf /etc/nginx/sites-enabled/ && sudo nginx -t && sudo systemctl restart nginx
curl --cacert ~/tls/ca.crt --resolve duka.test:443:127.0.0.1 https://duka.test/
```

4. `./lab test 36`

## The kata: How Long Have We Got?

Expired certificates take down big companies every year. In `kata.sh`, print how many whole days the certificate in the file named by the first argument is still valid, and end with 1 if that's less than 14. `openssl x509 -enddate` prints a date, and `date -d "$that" +%s` turns it into seconds.

## When you're stuck

- **`SSL certificate problem: unable to get local issuer certificate`**: the CA isn't known here. Give it with `--cacert`.
- **`no alternative certificate subject name matches`**: the name you visited isn't in `subjectAltName`. Did you forget `-copy_extensions copy`?
- **`key values mismatch`** from Nginx: the `.key` and `.crt` don't belong together. Make both again.
- **A browser on your laptop shows a red warning**: right, it doesn't know your CA. Don't add practice CAs to your real browser.

## Sources

- [OpenSSL: req](https://docs.openssl.org/3.5/man1/openssl-req/) and [x509](https://docs.openssl.org/3.5/man1/openssl-x509/)
- [Nginx: configuring HTTPS servers](https://nginx.org/en/docs/http/configuring_https_servers.html)
- [Mozilla SSL configuration generator](https://ssl-config.mozilla.org/)
- [MDN: Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security)
