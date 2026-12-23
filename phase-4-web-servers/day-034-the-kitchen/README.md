# Day 34: The Kitchen

## The brief

Until now the pages were finished files. A shop has to *think*: look up prices, add up a basket, save an order. That's a program, the **app**. Duka Letu's is written in Python, in `/shop/duka.py`. You don't need to understand its code. Your job is what every DevOps person does: run somebody else's app so that it starts by itself, restarts when it crashes, and keeps its secrets.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 34`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

- The app is written with **Flask**, which brings a small server for testing. When you use it, Flask itself warns you not to use it for real visitors.
- **Gunicorn** is the real one. It starts **workers**, processes that each answer requests, and replaces any that die.

```bash
gunicorn --chdir /srv/duka/app --bind 127.0.0.1:8000 --workers 1 --threads 4 duka:app
```

  `duka:app` means "the thing called `app` in `duka.py`". `--bind 127.0.0.1:8000` makes it answer only this machine: visitors will come through Nginx tomorrow. This app counts its requests in memory, so it gets one worker with four threads. Most apps take several workers.

- **Settings and secrets live outside the code**, in environment variables (Day 8). systemd can read them from a file:

```ini
[Service]
EnvironmentFile=/etc/duka/duka.env
StateDirectory=duka
```

```
SHOP_NAME=Duka Letu
DUKA_DATA=/var/lib/duka/duka.db
DUKA_TOKEN=change-me
```

- **That file holds a password.** Only root should read it: mode `600`. systemd reads it as root, then starts the app as an ordinary user.
- `StateDirectory=duka` makes `/var/lib/duka`, owned by the service's user: a place for its data.
- `ExecReload=/bin/kill -HUP $MAINPID` lets `systemctl reload` tell Gunicorn to start fresh workers without closing the door.

The app has two health pages: `/healthz` ("I'm alive") and `/readyz` ("I can do real work: the database answers"). You'll use both from Day 39 on.

## Steps

```bash
./lab start 34
./lab shell
```

1. `duka.service`: runs that Gunicorn command as the user `duka`, reads `/etc/duka/duka.env`, has the state directory `duka`, restarts on failure, supports reload, and is part of a normal start-up. Add `--no-control-socket`: Gunicorn 25's control file isn't needed here, and the user `duka` may not write in the app's folder.
2. `duka.env`: the shop's name `Duka Letu`, the version `1.0`, the data file `/var/lib/duka/duka.db`, and a token. Look at the top of `/shop/duka.py` for the names. (In a real repository, this file is **never** committed. You commit `duka.env.example`, with made-up values.)
3. `install.sh`: make the user `duka` if it's missing (no login, no home), copy `/shop/duka.py` to `/srv/duka/app/`, put the env file in place with mode `600` and root as owner, install the unit, and start it now and at every start-up. If the app was running already, restart it, so it gets the new version.
4. `./lab test 34`

## The kata: A Smaller Cage

If a stranger takes over the app, what can they touch? In `kata.conf`, write a drop-in with these limits: `NoNewPrivileges=yes` (can't gain more rights), `ProtectSystem=strict` (the whole disk is read-only, except its own state directory), `ProtectHome=yes` (no home folders) and `PrivateTmp=yes` (its own `/tmp`). `systemd-analyze security duka` gives a score before and after. The app must still take orders. (In the lab, systemd accepts all four, but a container isn't allowed to enforce the last three. On a real server it does.)

## When you're stuck

- **`status=217/USER`**: the user in the unit doesn't exist.
- **`ModuleNotFoundError: No module named 'duka'`**: `--chdir`, or the file isn't there.
- **`unable to open database file`**: the user `duka` can't write there. Is `DUKA_DATA` inside the state directory?
- **You changed the env file and nothing happened**: settings are read when the app starts. Restart it.

## Sources

- [Gunicorn: settings](https://gunicorn.org/reference/settings/)
- [Flask: deploying to production](https://flask.palletsprojects.com/en/stable/deploying/)
- [systemd.exec](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html)
- [The Twelve-Factor App: config](https://12factor.net/config)
