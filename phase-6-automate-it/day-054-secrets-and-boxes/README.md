# Day 54: Secrets and Boxes

## The brief

Two problems. `site.yml` has grown until nobody wants to open it. And the shop needs a password, everything is supposed to be in Git, and passwords must never be in Git. Today: tidy boxes, and a safe.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 54`, and go in with `./lab shell control-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

**A role** is a folder with a fixed shape. Ansible finds each part by its place:

```
roles/shop/
  tasks/main.yml        what should be true
  handlers/main.yml     what to do after a change
  templates/            blanks to fill in
  defaults/main.yml     values anyone may overrule
```

Then the playbook is short:

```yaml
- name: The web servers
  hosts: web
  become: true
  roles:
    - shop
```

Names of variables in a role start with the role's name (`shop_port`), so that two roles don't collide.

**Ansible Vault** encrypts a value. What goes in Git is a block of numbers that's worthless without the vault's password:

```bash
ansible-vault encrypt_string --name shop_token "$(openssl rand -hex 16)"
```

It prints this, for you to paste in `group_vars/web.yml`:

```yaml
shop_token: !vault |
          $ANSIBLE_VAULT;1.1;AES256
          6233...
```

- **The vault's password is not in the repo.** In the lab it's in `~/.vault-pass` on `control-01`, and `ansible.cfg` says so (`vault_password_file`). At work it's in the team's password manager.
- **Secrets leak on the screen too.** `--diff` shows the lines that changed, and logs keep them for years. `no_log: true` on a task hides everything it says. So does `diff: false`, for the diff only.
- **Encrypted isn't the end.** The token is readable on the server, so its file is `0600`. And if a secret was ever in Git unencrypted, replace it. Deleting isn't enough (Day 51).

## Steps

```bash
./lab start 54
./lab shell control-01
```

The shop is a program again (Day 34): `/shop/duka.py`, run by gunicorn. Its unit is given: `roles/shop/templates/duka.service.j2`.

1. Role `shop`:
   - `defaults/main.yml`: `shop_port: 8000` and `shop_name: Duka Letu`
   - a system user `duka`, the program at `/srv/duka/app/duka.py`, and a folder `/srv/duka/data` that belongs to `duka` (`0750`)
   - `/etc/duka/duka.env` from a template of yours, `0600`, with `SHOP_NAME`, `DUKA_DATA=/srv/duka/data/duka.db` and `DUKA_TOKEN`; nothing about it on the screen
   - the unit, with a handler that reloads systemd and restarts the shop
   - `duka` started and enabled
2. `group_vars/web.yml`: `shop_token`, encrypted with the vault. Choose your own token.
3. `site.yml`: the role, for the group `web`. For `web-02` only, `shop_name` is `Duka Letu Mpya`: that goes in `host_vars/web-02.yml`.
4. `./lab test 54`

## The kata: Leak Check

In `kata.sh`: the argument is a folder. Print `FILE:LINE` for every line that looks like a secret in plain text, and end with 1 if there are any. It looks like one if a name containing `password`, `token` or `secret` (upper or lower case) is followed by `:` or `=` and a value. Not a secret: an empty value, a value that starts with `!vault`, or one with `{{`. Don't look inside `.git`.

(In real life, use a finished one: [gitleaks](https://github.com/gitleaks/gitleaks).)

## When you're stuck

- **`Attempting to decrypt but no vault secrets found`**: Ansible can't find `~/.vault-pass`, or you aren't in `~/play`.
- **`Decryption failed`**: the value was encrypted with another password.
- **The shop has the old token**: did the template notify the handler?
- **`Could not find or access 'duka.env.j2'`**: templates of a role go in the *role's* `templates/`.

## Sources

- [Ansible: roles](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_reuse_roles.html)
- [Ansible: protecting data with Vault](https://docs.ansible.com/ansible/latest/vault_guide/index.html)
- [OWASP: secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
