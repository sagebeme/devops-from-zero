# Day 27: Keys, Not Passwords

## The brief

Until now `./lab shell` carried you into the servers by magic. Real servers are in another building, often another country, and you reach them with **SSH**: a terminal on a far machine, with everything encrypted on the way. A server on the internet is attacked with guessed passwords all day long. So you'll use a **key**, which can't be guessed.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 27`, and go in with `./lab shell admin-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

A key comes in two halves:

- the **private key** (`~/.ssh/duka`) stays on your machine. Never copy it, email it, or put it in Git. Whoever has it *is* you.
- the **public key** (`~/.ssh/duka.pub`) goes on every server that should let you in, as one line in `~/.ssh/authorized_keys` there. It's safe to share.

The server uses the public half to set a puzzle that only the private half can solve. The key itself never travels.

```bash
ssh-keygen -t ed25519 -C "amina on admin-01" -f ~/.ssh/duka     # make a pair
ssh-copy-id -i ~/.ssh/duka.pub web-01        # put the public half on a server you can already enter
ssh -i ~/.ssh/duka web-01                    # go in
ssh web-01 uptime                            # run one command there and come back
```

- **Ed25519** is the kind to make today: short, fast and strong. You'll still see older `rsa` ones.
- `ssh-keygen` asks for a **passphrase**, which locks the private key file itself. **Use one on your own laptop**; `ssh-agent` remembers it for you while you're logged in. In the lab, and for keys that robots use, `-N ''` means none.
- **Permissions matter:** `~/.ssh` must be `700` and private keys `600`, or SSH refuses them.
- **The first time**, SSH shows the server's **fingerprint** and asks if you trust it. It then remembers it in `~/.ssh/known_hosts`. If it ever warns `REMOTE HOST IDENTIFICATION HAS CHANGED`, stop: either the server was rebuilt, or someone is pretending to be it. Find out which.
- `~/.ssh/config` saves typing:

```
Host shop
    HostName web-01
    User amina
    IdentityFile ~/.ssh/duka
```

Now `ssh shop` is enough.

## Steps

```bash
./lab start 27
./lab shell admin-01
```

You're on `admin-01`, standing in for your laptop. An old key, `~/.ssh/old_key`, already opens `web-01` and `web-02`: `ssh -i ~/.ssh/old_key web-01`.

1. `0-make_key.sh`: make an Ed25519 key at `~/.ssh/duka`, without a passphrase, with the comment `amina@duka`, asking no questions. If the key is already there, leave it alone.
2. `1-give_key.sh`: put the public half on the server named by the first argument, going in with the old key. (`-o IdentityFile=~/.ssh/old_key` tells `ssh-copy-id` what to use; `-o StrictHostKeyChecking=accept-new` trusts a server you've never met, but still refuses a *changed* one. Add `-f`; "When you're stuck" says why.)
3. `2-ssh_config`: a config file with two names: `shop` for `web-01` and `spare` for `web-02`, both as `amina` with the new key.
4. `3-ask_everyone.sh`: arguments are server names. For each, print `NAME: ` and what `hostname` says there. If one can't be reached in 3 seconds, print `NAME: unreachable` and carry on.
5. `./lab test 27`

The tests run each step on servers prepared for it.

## The kata: Take Back the Key

Someone left the company. In `kata.sh`, the first argument is a file like `authorized_keys`, and the second is a key's comment, for example `otieno@laptop`. Remove exactly the lines whose *last* word is that comment, and keep the file's permissions at `600`.

## When you're stuck

- **`Permission denied (publickey)`**: add `-v` and read which keys it offered. Then check that the public half is in `authorized_keys` *on the server*, for the right user.
- **`ssh-copy-id` says `All keys were skipped because they already exist`, but the new key doesn't work**: it tests whether it can already get in, and it can, with the *old* key. `-f` makes it add the new key without that test.
- **`WARNING: UNPROTECTED PRIVATE KEY FILE!`**: `chmod 600` it.
- **A script hangs at "Are you sure you want to continue connecting"**: `accept-new`, as above. For scripts add `-o BatchMode=yes` too: it fails rather than asks.
- **Inside a `while read` loop only the first server is asked**: `ssh` swallowed the rest of the list. Use `ssh -n`, or a `for` loop.

## Sources

- [OpenSSH manual pages](https://www.openssh.com/manual.html)
- [Ubuntu Server: OpenSSH](https://documentation.ubuntu.com/server/how-to/security/openssh-server/)
