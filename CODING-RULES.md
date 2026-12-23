# How we write things in this course

Nine habits, for scripts and for settings. The solutions keep to them, and so should you.

**1. Know what "done" means before you start.** Say it in one sentence: "`http://` sends people to `https://`." Then you know what to test.

**2. Do only what was asked.** No extra options "for later". Less to read means less to break.

**3. Stop when something fails.** Scripts that change things start with `set -euo pipefail` (Day 16). A script that carries on after a mistake makes a second one.

**4. Safe to run twice.** The second time, nothing should change, and nothing should break. Ansible calls that idempotent (Day 52). Ask "is it there already?" before you make something.

**5. Quotes around variables**, always: `"$file"`. One name with a space in it is enough to delete the wrong thing (Day 8).

**6. Check before you switch.** Every program that reads settings can check them first:

```bash
shellcheck script.sh
sudo nginx -t
sudo haproxy -c -f /etc/haproxy/haproxy.cfg
sudo sshd -t
promtool check config prometheus.yml
```

Then `reload`, not `restart`, when the program can do it.

**7. Comments say why, not what.** `# 22 first, or we lock ourselves out` helps. `# allow port 22` doesn't.

**8. No secrets in files that are shared.** No passwords, keys or tokens in Git, not even "just for now": Git never forgets. They belong in a file with `600` outside the repo (Day 34), or in a vault (Day 54). If one gets out, change it. Deleting it isn't enough.

**9. Look before you delete.** Put `echo` in front of the command, or `ls` in place of `rm`. Read what it would do. Then do it.

## Before you say "it works"

- You tried it as the customer would: from another machine, not only from the server itself.
- You tried what should *not* work: the closed port, the wrong password, the server that's down.
- `./lab test N` passes.
- You could explain each line to Otieno.
