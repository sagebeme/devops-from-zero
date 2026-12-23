# Duka Letu: what to do when I'm away

## What runs where

`lb-01` takes visitors on 443 (HAProxy). `web-01` and `web-02` run Nginx, and the shop (`duka`) behind it.

```bash
systemctl status haproxy      # on lb-01
systemctl status nginx duka   # on a web server
```

## Is it healthy?

On `lb-01`. `failed: 0` and a number next to both servers is good.

```bash
bash /work/check.sh
```

## A web server is down

Customers don't notice while the other one works. On the server that's down, read why, then restart it:

```bash
sudo journalctl -u duka -n 30 --no-pager
sudo systemctl restart duka
```

## Undo

Settings are in Git. Go back to the last version that worked and run the setup script again. It's safe to repeat.

```bash
git log --oneline
bash /work/setup-lb.sh
```
