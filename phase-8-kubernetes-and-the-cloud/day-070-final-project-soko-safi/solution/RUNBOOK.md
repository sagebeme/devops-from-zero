# Soko Safi: what you have to know

You work from `control-01`, in the folder with these files. The vault's password (`~/.vault-pass`) and the certificate (`~/tls`) aren't in Git. They're in the safe.

## The servers

| Server | Its job | Who reaches it |
|---|---|---|
| `lb-01` | HAProxy: the front door, HTTPS | everyone, 80 and 443 |
| `web-01`, `web-02` | the shop, port 8000 | `lb-01` and `mon-01` |
| `db-01` | MySQL, and the nightly backup | `web-01` and `web-02` |
| `mon-01` | Prometheus | nobody. Use a tunnel |

## Is it well?

```bash
curl -i --cacert ~/tls/soko.crt https://soko.test/readyz
ssh -L 9090:127.0.0.1:9090 mon-01
```

With the second command running, open <http://localhost:9090/alerts> in your browser. All green is good.

## Build a server again

Put an empty Ubuntu there, with the same name and Amina's key. If it was `db-01`, read "Bring back a backup" first. Then:

```bash
bash build.sh
```

It repairs only what's missing. It's safe to run at any time.

## A new version

```bash
bash update.sh 2.1
```

One server after the other. Customers notice nothing. If the first server doesn't get well, it stops, and the second one goes on selling with the old version. Then run it again with the old number. If you want to keep a version, write its number in `group_vars/all.yml`, or the next `build.sh` brings back the old one.

## Bring back a backup

On `db-01`. First beside the real one, never over it:

```bash
sudo ls -t /var/backups/shop
sudo mysql -e "CREATE DATABASE old"
sudo zcat /var/backups/shop/FILE | sudo mysql old
sudo mysql -e "SELECT COUNT(*) FROM old.orders; SELECT COUNT(*) FROM duka.orders"
```

Look at both. Then copy what's missing (Day 44), and remove `old`. The backups are on `db-01` itself. **If that server burns, they burn with it.** Copying them to another place is the most important thing that's still missing.

## When it's down

Follow the customer, and stop at the first step that fails:

```bash
curl -i --cacert ~/tls/soko.crt https://soko.test/        # 1. the door. 503: no healthy web server behind it
ssh web-01 'curl -i http://127.0.0.1:8000/healthz'        # 2. the program
ssh web-01 'curl -i http://127.0.0.1:8000/readyz'         # 3. can it reach its data?
ssh web-01 'sudo journalctl -u duka -n 30'                #    if not: why not?
ssh db-01 'systemctl status mysql; df -h /'               # 4. the database, and its disk
```

Then tell people, repair, and write down what happened (Day 50).
