# Day 11: The Software Shop

## The brief

On your phone, new software comes from an app store. On Ubuntu it comes from **apt**, which downloads **packages** (a program with its files and settings) from Ubuntu's own store, checks they haven't been tampered with, and fetches whatever else they need. It's also how a server gets its security fixes, and that is the most important boring job in this course.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 11`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
sudo apt-get update                  # fetch the current LIST of packages. Installs nothing
sudo apt-get install -y hello        # install one. -y answers "yes" for you
sudo apt-get upgrade                 # bring everything installed up to date
sudo apt-get remove hello            # uninstall, keep its settings
sudo apt-get purge hello             # uninstall, delete its settings too
sudo apt-get autoremove              # remove helpers nobody needs any more
apt-cache policy hello               # which version is installed, which is on offer
apt-cache search "web server"        # look for something
dpkg -l | grep nginx                 # what's installed
dpkg -L hello                        # which files did it bring?
dpkg -S /usr/bin/curl                # which package owns this file?
sudo apt-mark hold hello             # don't upgrade this one
```

- **`update` first, `install` second.** An old list points at files that have moved, and you get `404 Not Found`.
- By hand, plain `apt` is prettier. In scripts use `apt-get`: its behaviour doesn't change between versions, and `apt` itself warns you about that.
- **Never `curl something | sudo bash` from a site you don't know.** That gives a stranger root. Packages from Ubuntu are signed, and apt checks the signature.
- **Security updates:** Ubuntu's server edition has a package called `unattended-upgrades` that installs them by itself. Leave it on.
- **Every release ends.** Ubuntu 26.04 LTS ("long-term support") gets standard updates for five years, until 2031. A release without LTS gets nine months. After that a server still works, but its holes stay open. Check yours at [endoflife.date](https://endoflife.date/ubuntu).

## Steps

This day needs the internet, because it downloads from Ubuntu. (About 40 MB for the list.)

```bash
./lab start 11
./lab shell
```

1. `0-refresh.sh`: fetch the current package list.
2. `1-install.sh`: install the package `hello` with no questions asked.
3. `2-who_owns.sh`: print the name of the package that owns the file given as the first argument, and nothing else. (`dpkg -S` prints `package: /path`. Cut at the `:`.)
4. `3-remove.sh`: remove `hello` and its settings, with no questions asked.
5. `4-freeze.sh`: hold `nginx`, so an upgrade can't surprise the shop on a Friday night.
6. `./lab test 11`

## The kata: Is It Installed?

In `kata.sh`, print `yes` if the package named by the first argument is installed, and `no` if it isn't. `dpkg-query -W -f='${Status}' NAME` prints `install ok installed` for an installed one. Join commands with `&&` ("if that worked") and `||` ("if it didn't"). Send complaints to `/dev/null`.

## When you're stuck

- **`Unable to locate package`**: you haven't run `update` in this server, or the name is wrong.
- **`Permission denied` on a lock file**: you need `sudo`.
- **`Could not get lock`**: another apt is running, often the automatic updates. Wait a minute; don't delete the lock.
- **The script waits forever**: it's asking "yes or no?" and nobody's there. Add `-y`.

## Sources

- [Ubuntu Server: package management](https://documentation.ubuntu.com/server/how-to/software/package-management/)
- [Ubuntu release cycle](https://ubuntu.com/about/release-cycle)
- [Debian Administrator's Handbook: apt](https://debian-handbook.info/browse/stable/apt.html)
