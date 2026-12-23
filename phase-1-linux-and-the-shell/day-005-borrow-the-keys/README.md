# Day 5: Borrow the Keys

## The brief

Duka Letu is hiring. Wanjiru will manage the website, and she needs an account, a place in the `web` group, and the right to do *one* job as an administrator. Not every job: one. Today you create people, hand files over to them, and lend out power carefully.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 5`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

The user **root** can do anything on a Linux machine. Nobody works as root all day, because one typo then has no limits. Instead you work as yourself and put **`sudo`** in front of the single command that needs root's power. It also writes down who ran what.

```bash
sudo useradd --create-home --shell /bin/bash wanjiru   # a new user with a home folder
sudo groupadd web                                      # a new group
sudo usermod -aG web wanjiru                           # -a: add her to it as well as her other groups
id wanjiru                                             # check
sudo chown wanjiru:web index.html                      # new owner and group
sudo chown -R wanjiru:web /srv/duka/site               # a folder and everything in it
sudo -l -U wanjiru                                     # what may she run with sudo?
sudo -u wanjiru whoami                                 # run one command as her
```

- **`usermod -G` without `-a` replaces all of someone's groups.** On a real server that can take away their `sudo` and lock them out. Always write `-aG`.
- `useradd` is the plain tool that works the same everywhere. `adduser`, on Ubuntu, asks questions and is friendlier by hand. In scripts, use `useradd`.
- Who may use `sudo` is decided by files in `/etc/sudoers.d/`. One line looks like this:

```
wanjiru ALL=(root) NOPASSWD: /usr/bin/systemctl reload nginx
  who   where  as whom            exactly which command
```

- **A mistake in those files can break `sudo` for everyone**, so check a new file first: `sudo visudo -cf FILE`. Then put it in place with `sudo install -m 440 FILE /etc/sudoers.d/`. `install` copies a file and sets its permissions in one go.
- The file name mustn't contain a dot: `sudo` skips files like `wanjiru.txt` without a word.

## Steps

**Careful:** these commands change accounts. Do them only in the lab today.

```bash
./lab start 5
./lab shell
```

1. `0-add_group_and_user.sh`: create the group `web`, and the user `wanjiru` with a home folder and `/bin/bash` as her shell.
2. `1-join_the_group.sh`: add `wanjiru` to `web` *as well as* the group she's already in (`cashiers`).
3. `2-hand_over_the_site.sh`: make `wanjiru` the owner, and `web` the group, of `/srv/duka/site` and everything in it.
4. `3-one_job_only` is a sudoers file, not a script. Let `wanjiru` run exactly `/usr/bin/systemctl reload nginx` as root, with no password.
5. `4-install_the_rule.sh`: check `/work/3-one_job_only` with `visudo`, and only if it's right, install it as `/etc/sudoers.d/wanjiru` with mode `440`. (`A && B` runs B only if A worked.)
6. `./lab test 5`

The test server for tasks 2 to 5 already has the group and the user, so the tasks can be done in any order. In your own lab, do them in order.

## The kata: Who Has a Real Shell?

In `kata.sh`, print the names of the users whose shell is `/bin/bash`, one per line, sorted. Users are listed in `/etc/passwd`, one per line, with parts split by `:`. The first part is the name and the last is the shell. `grep ':/bin/bash$' FILE` keeps the right lines, `cut -d: -f1` keeps the first part, and `sort` sorts. Join them with `|`.

## When you're stuck

- **`Permission denied`** from `useradd` or `chown`: you forgot `sudo`.
- **`useradd: user 'wanjiru' already exists`**: you ran it before. `./lab reset`.
- **`cashiers` disappeared from `id wanjiru`**: `-G` without `-a`.
- **`visudo` reports a syntax error**: the command needs its full path, and there's a `:` after `NOPASSWD`.
- **`sudo: a password is required`** when you try it as Wanjiru: the command you typed isn't *exactly* the one in the rule. That's the rule working.

## Sources

- [sudoers manual](https://www.sudo.ws/docs/man/sudoers.man/)
- [Ubuntu Server: user management](https://documentation.ubuntu.com/server/how-to/security/user-management/)
