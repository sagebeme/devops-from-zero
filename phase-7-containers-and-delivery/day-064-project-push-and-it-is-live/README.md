# Day 64: Project: Push, and It's Live

## The brief

Everything from this phase, joined up. Wanjiru writes code, says `git push`, and half a minute later it's in the shop. Or it isn't, because a test was red, and the customers never knew. Nobody logs in to the server any more. You build the machine that does it, and you'll see that there's no magic in it, only a Git repo and a script.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 64`, and go in with `./lab shell dev-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

- **A bare repo** is a Git repo without working files, a place to push to. That's what GitHub has for you. `git init --bare --initial-branch=main /srv/git/shop.git` makes your own, on your own server.
- **A hook** is a script that Git runs when something happens. **`hooks/post-receive`** in a bare repo runs after a push. For each branch pushed, it gets a line `OLD NEW REF` on its input (`REF` is `refs/heads/main`). What it prints appears on the screen of whoever pushed, after `remote:`.
- **Folders for versions.** Each version gets its own folder, and a link says which is live:

```
/srv/duka/releases/3f9c2d1.../
/srv/duka/releases/81ab04e.../
/srv/duka/current -> releases/81ab04e...
```

  Going back means pointing the link somewhere else. `ln -sfn` removes the old link and makes a new one, so for a moment there's none. Make it beside and move it over, and there's never a gap: `ln -sfn NEW current.new && mv -T current.new current`.
- **`git --git-dir=REPO archive COMMIT | tar -x -C FOLDER`** unpacks one version, without Git's own files.
- **`flock`** locks a file. A second script that wants the same lock waits. So two pushes at once go one after the other.
- **A robot gets only the rights it needs.** The user `deploy` owns the releases, and may do exactly one thing as root: restart the shop. That goes in a file in `/etc/sudoers.d/`: `deploy ALL=(root) NOPASSWD: /usr/bin/systemctl restart duka`. Check it with `visudo -cf FILE` first: a mistake in there locks `sudo` for everybody.

On GitHub the parts have other names: the runner checks (Day 62), the registry keeps the box (Day 63), and a deploy job tells the server. The order is the same: **check, put in place, switch, ask if it's well, go back if not.**

## Steps

```bash
./lab start 64
./lab shell dev-01                 # Wanjiru's laptop: her code is in ~/shop
```

`web-01` is the server. Amina's key opens both. `~/shop` on `dev-01` is a repo with `duka.py` and `test_shop.py`, which runs with `python3 -m unittest`.

1. `duka.service`: the shop as the user `duka`, from `/srv/duka/current`, port 80 on every address. A port under 1024 needs `AmbientCapabilities=CAP_NET_BIND_SERVICE`. Settings from `/srv/duka/current/version.env` (`APP_VERSION`), and `DUKA_DATA` in a `StateDirectory`.
2. `setup-server.sh`, on `web-01`: the users `duka` and `deploy` (with `/bin/bash`, and Amina's `authorized_keys`), the bare repo and `/srv/duka/releases`, both belonging to `deploy`, the hook, the line for `sudo`, and the service (enabled, but there's nothing to start yet). Safe to run again.
3. `post-receive`, only for `main`:
   - unpack into `releases/COMMIT`, with `version.env` holding the commit's first 7 characters
   - run the tests in there. Red: remove the folder, say so, and leave the shop alone
   - switch the link, restart, and wait up to 10 seconds for `http://127.0.0.1/readyz`
   - not well: back to the old link, restart, and say so
   - keep the 5 newest releases
4. From `dev-01`: `git remote add live deploy@web-01:/srv/git/shop.git`, change the greeting, commit, `git push live main`, and look at `curl http://web-01/`.
5. `./lab test 64`

## The kata: Which One Is Live?

In `kata.sh`, on `dev-01` in the repo's folder: the argument is the server's address. The page says `Version abc1234`. Print the line from `git log` that belongs to it, and how many commits of `main` aren't live yet:

```
abc1234 Say karibu
2 commits waiting
```

## When you're stuck

- **`remote: fatal: not a git repository: '.'`**: inside a hook, Git sets `GIT_DIR`. Give `--git-dir` yourself.
- **The push says "ok" though the deploy failed**: `post-receive` comes too late to refuse a push. The code is in the repo, and not in the shop. (`pre-receive` could refuse it.)
- **`Permission denied` when unpacking**: who owns `/srv/duka/releases`? And which user runs the hook?
- **`sudo: a password is required`**: the command must be written exactly as in the sudoers file, with its whole path.

## Sources

- [Pro Git: Git hooks](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks) and [Git on the server](https://git-scm.com/book/en/v2/Git-on-the-Server-The-Protocols)
- [githooks: post-receive](https://git-scm.com/docs/githooks#post-receive)
- [sudoers(5)](https://www.sudo.ws/docs/man/sudoers.man/)
