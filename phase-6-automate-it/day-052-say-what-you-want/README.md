# Day 52: Say What You Want

## The brief

Yesterday's script looks after one file on one server. The shop has four servers, and soon ten. **Ansible** is a free tool that does the same thing properly: you write down how servers should *be*, and it logs in to each one by SSH and changes only what isn't so yet.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 52`, and go in with `./lab shell control-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

You work from one machine, the **control node**. The others need nothing but SSH and Python.

**The inventory** lists your servers in groups:

```yaml
web:
  hosts:
    web-01:
    web-02:
```

**A playbook** says what should be true:

```yaml
- name: The web servers
  hosts: web
  become: true                              # as root, through sudo
  tasks:
    - name: Nginx is running, and starts by itself
      ansible.builtin.service:
        name: nginx
        state: started
        enabled: true
```

- Each task uses a **module**: `apt` (packages), `copy` (files), `file` (folders, links, permissions), `user`, `service`. `ansible-doc ansible.builtin.copy` explains one.
- You don't write "start Nginx" but "Nginx is **started**". So you can run it a hundred times. The second time says `ok` everywhere and `changed=0`. That's the "safe to run again" you've built by hand since Day 21. The word for it is **idempotent**.
- **`command` and `shell`** run anything, and can't know if it was needed. Use them only when there's no module.

```bash
play site.yml --check --diff        # what WOULD change? Change nothing
play site.yml
play site.yml --limit web-01        # one server first
ansible web -m ansible.builtin.ping # can you reach them all? (run this in ~/play)
```

(`play` is this course's small helper: it copies `/work` to `~/play` and runs `ansible-playbook` there. Ansible ignores settings in a folder everyone may write to, and `/work` can be one.)

## Steps

```bash
./lab start 52
./lab shell control-01
```

1. `inventory.yml`: the group `web` with `web-01` and `web-02`. (`ansible.cfg` is given: it says where the inventory is.)
2. `site.yml`, for the group `web`:
   - the package `nginx` is present
   - `duka.conf` is at `/etc/nginx/sites-available/duka`, with a link to it in `sites-enabled`
   - `index.html` is at `/var/www/html/index.html`
   - `nginx` is started and enabled
3. Look first (`--check --diff`), then run it, then run it again. Is it `changed=0`?
4. `ansible-lint` in `~/play` reads your playbook and complains about bad habits.
5. `./lab test 52`

## The kata: Staff Changes

In `kata.yml`, for `web`: Wanjiru gets a user `wanjiru`, in the group `sudo`, with `wanjiru.pub` as her SSH key (`~/.ssh/authorized_keys`, `600`, in a folder with `700`, both hers). The user `barasa`, who has left, is gone, with his home folder.

## When you're stuck

- **`UNREACHABLE`**: SSH. Does `ssh web-01` work from `control-01`?
- **`Missing sudo password`**: the user can't use `sudo` without one. On your own servers: `--ask-become-pass`.
- **`mode: 644`** is read as an ordinary number. Write `mode: "0644"`, in quotes.
- **YAML complains far from the mistake**: check the spaces of the lines *above* it.
- **The kata's second run changes something**: is a folder's owner changing back and forth between two tasks?

## Sources

- [Ansible: getting started](https://docs.ansible.com/ansible/latest/getting_started/index.html)
- [Ansible: the built-in modules](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/index.html)
- [ansible-lint: rules](https://docs.ansible.com/projects/lint/rules/)
