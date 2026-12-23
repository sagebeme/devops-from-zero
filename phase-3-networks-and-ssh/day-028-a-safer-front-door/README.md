# Day 28: A Safer Front Door

## The brief

Wanjiru updates the website on `web-01`, and the changes have to reach `web-02`. Meanwhile, the log on `web-01` shows strangers trying passwords every few seconds. Today you copy files the fast way, then change the SSH server so that guessing passwords is pointless.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 28`, and go in with `./lab shell web-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
scp notes.txt web-02:/tmp/                      # copy one file there
rsync -av site/ web-02:/srv/duka/site/          # copy only what changed
rsync -av --delete site/ web-02:/srv/duka/site/ # and remove there what's gone here
rsync -avn --delete ...                         # -n: just SAY what it would do
ssh -N -L 9000:localhost:8000 web-02            # a tunnel
```

- **The slash at the end matters.** `site/` means "what's in site". `site` means the folder itself, and you'd get `site/site`.
- **`--delete` with the wrong folder empties the other side.** Run it with `-n` first, every time.
- **A tunnel** lets you reach a door that's only open on the far machine itself. `-L 9000:localhost:8000` means: my port 9000 leads to what the far machine calls `localhost:8000`. That's how you use a private database or dashboard without opening it to the world. `-f` puts it in the background.

**The SSH server's settings** are in `/etc/ssh/sshd_config`, and your changes go in a small file in `/etc/ssh/sshd_config.d/`. **The first file to mention a setting wins**, in alphabetical order. That's why a name like `10-duka.conf` beats the `50-...` file that some hosting companies put there.

| Setting | Means |
|---|---|
| `PasswordAuthentication no` | keys only |
| `KbdInteractiveAuthentication no` | the other way of asking for a password, off too |
| `PermitRootLogin no` | log in as yourself, then `sudo` |
| `MaxAuthTries 3` | hang up after 3 wrong tries |
| `AllowUsers amina` | nobody else at all |

```bash
sudo sshd -t                      # any mistakes in the settings? silence is good
sudo sshd -T | grep -i password   # what's really in force
sudo systemctl reload ssh         # use them. Open sessions stay open
```

## Steps

**Careful:** a mistake here on a real server locks you out. The rule that saves you: **keep your session open, and test a new login in a second terminal before you close it.** And never turn passwords off before your key works.

```bash
./lab start 28
./lab shell web-01
```

A key from `web-01` to `web-02` is ready.

1. `0-push_site.sh`: make `/srv/duka/site` on `web-02` exactly like the one here. Files that are gone here must go there too.
2. `1-hardening.conf`: the first four settings in the table.
3. `2-apply.sh`: runs on the server being made safer. The first argument is a settings file. Install it as `/etc/ssh/sshd_config.d/10-duka.conf`, check with `sshd -t`, and reload. **If the check fails, take the file away again** and end with a non-zero code, so that a typo can never lock you out.
4. `3-tunnel.sh`: `web-02` has a stock page on port 8000 that only answers on its own `127.0.0.1`. Open a tunnel from port 9000 here, in the background. If the tunnel can't be made, fail. (`-o ExitOnForwardFailure=yes`)
5. `./lab test 28`

## The kata: Through the Gate

Many companies have one server that faces the internet, the **bastion**, and reach the rest through it. In `kata_config`, write an SSH config where `stock` means the server `web-02`, user `amina`, going through `web-01` on the way. The setting is `ProxyJump`.

## When you're stuck

- **`sshd: no hostkeys available`** or `Missing privilege separation directory`: you ran it without `sudo`.
- **Passwords are still allowed**: another file mentions the setting earlier. `sudo sshd -T` shows the truth.
- **`bind: Address already in use`**: your last tunnel is still open. `pkill -f 9000:localhost:8000`.
- **`rsync: ... Permission denied (13)`**: the user on the far side can't write in that folder.
- **You really did lock yourself out**: hosting companies have an emergency console on their website. Look for it *before* you need it.

## Sources

- [sshd_config(5)](https://man.openbsd.org/sshd_config)
- [rsync manual](https://download.samba.org/pub/rsync/rsync.1)
- [Mozilla: OpenSSH guidelines](https://infosec.mozilla.org/guidelines/openssh)
