# Day 19: Always On

## The brief

The shop's little website runs when you start it, and stops when you log out, when it crashes, and when the server restarts. A shop can't work like that. On Linux the program that keeps other programs alive is **systemd**: the first process to start, and the parent of everything else. You give it a short file about your program, and it does the rest.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 19`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

A program that systemd looks after is a **service**. The file that describes it is a **unit file**, and yours go in `/etc/systemd/system/`.

```ini
[Unit]
Description=What this is, in plain words
After=network.target

[Service]
User=www-data
ExecStart=/usr/bin/python3 /srv/app/main.py
Restart=on-failure
RestartSec=1

[Install]
WantedBy=multi-user.target
```

- `ExecStart` needs the **full path** of the program. It isn't a shell line, so `|`, `>` and `&&` don't work.
- `User` is who the program runs as. **Not root.** If someone breaks into the program, they get only what that user can do.
- `Restart=on-failure` starts it again if it crashes, but not if you stop it.
- `WantedBy=multi-user.target` means "part of a normal start-up". It matters when you `enable` the service.

```bash
sudo systemctl daemon-reload            # I changed a unit file; read them again
sudo systemctl start duka-site          # now
sudo systemctl enable duka-site         # at every start-up
sudo systemctl enable --now duka-site   # both
systemctl status duka-site              # is it running? plus its last log lines
systemctl is-active duka-site           # one word, good for scripts
sudo systemctl restart duka-site        # stop, then start
sudo systemctl stop duka-site
systemd-analyze verify FILE             # look for mistakes in a unit file
```

- **`start` and `enable` are two different things.** Forget `enable`, and the site vanishes at the next restart, months from now, at night.
- To change a packaged service, don't edit its file, because an update would overwrite it. Add a small **drop-in** file: `/etc/systemd/system/NAME.service.d/anything.conf`, with only the lines you're changing.

## Steps

```bash
./lab start 19
./lab shell
systemctl status ssh
```

The website is in `/srv/duka/site`. Python can serve a folder of files: `/usr/bin/python3 -m http.server 8000 --directory /srv/duka/site`. (Fine for practice. Phase 4 has the real thing.)

1. `duka-site.service`: a unit file for that command. It runs as the user `duka` (already there), restarts one second after a crash, and is part of a normal start-up.
2. `install.sh`: put `/work/duka-site.service` in place with mode `644`, make systemd read it, and make it run now and at every start-up. Running `install.sh` twice mustn't fail.
3. Break it on purpose. In the lab: `sudo pkill -KILL -u duka`, wait two seconds, then `systemctl status duka-site`. It's back, with a new PID.
4. `./lab test 19`

## The kata: A Small Change

In `kata.conf`, write a drop-in for `duka-site` that gives the program the environment variable `SHOP=Duka Letu` and limits its memory to 100 MB. The settings are `Environment=` and `MemoryMax=`. An `Environment` value with a space goes in quotes: `"NAME=two words"`.

## When you're stuck

- **`Failed with result 'exit-code'`**: the program itself complained. `journalctl -u duka-site -n 20` shows what it said.
- **`status=203/EXEC`**: the path in `ExecStart` is wrong, or the file isn't allowed to run.
- **`Start request repeated too quickly`**: it crashed again and again and systemd gave up. Fix the cause, then `sudo systemctl reset-failed duka-site`.
- **Your change does nothing**: `daemon-reload`, then `restart`.

## Sources

- [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) and [systemd.unit](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html)
- [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html)
