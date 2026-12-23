# Day 53: Fill In the Blanks

## The brief

Five shops share the web servers now, and their settings files differ in two words each. You could keep five copies. Then someone changes a line in four of them. Today you write the file once, with blanks, and keep what's different in a list.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 53`, and go in with `./lab shell control-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

**Variables** live beside the inventory. Ansible reads `group_vars/web.yml` for the group `web`, by its name:

```yaml
shops:
  - name: duka
    greeting: Karibu Duka Letu
```

**A template** is a file with blanks, in a language called **Jinja2**. Its name ends in `.j2`:

```jinja
{% for shop in shops %}
server {
    listen 80;
    server_name {{ shop.name }}.duka.test;
}
{% endfor %}
```

`{{ }}` prints a value. `{% %}` does something: `for`, `if`. The module is `ansible.builtin.template`, used like `copy`.

**A handler** is a task that runs only if another task *changed* something, once, at the end:

```yaml
  tasks:
    - name: The shops' settings are in place
      ansible.builtin.template:
        src: shops.conf.j2
        dest: /etc/nginx/sites-available/shops
        mode: "0644"
      notify: Reload Nginx
  handlers:
    - name: Reload Nginx
      ansible.builtin.service:
        name: nginx
        state: reloaded
```

- Ten changes, one reload. No change, no reload.
- **A trap:** if a later task fails, the play stops *before* the handlers. The file is new, and Nginx still has the old one in its head. The next run sees no change, so it doesn't reload either. `--force-handlers` runs them anyway.
- **Check before you reload.** `ansible.builtin.command: nginx -t`, with `changed_when: false`, because it only looks. Some programs can check a file even before it's in place: `validate: haproxy -c -f %s`.

## Steps

```bash
./lab start 53
./lab shell control-01
```

1. `group_vars/web.yml`: three shops: `duka` ("Karibu Duka Letu"), `mama` ("Mama Mboga") and `fundi` ("Fundi Viatu").
2. `shops.conf.j2`: for each shop a `server` block for `NAME.duka.test`, with `root /srv/shops/NAME`. Any other name gets the status 444. (That's Nginx for "hang up". Day 33 did this.) The first line is a comment that says Ansible writes this file.
3. `site.yml`: for each shop, a folder `/srv/shops/NAME` and an `index.html` with its greeting (`loop`, and `content:` of the module `copy`). Then the template, the link in `sites-enabled`, a check with `nginx -t`, Nginx started and enabled, and the handler.
4. Add a fourth shop. How many lines did you write? Look with `play site.yml --check --diff`.
5. `./lab test 53`

## The kata: The Door Knows Everyone

In `haproxy.cfg.j2`, write the load balancer's settings so that its `server` lines come from the inventory: one for each host in the group `web`. (`groups['web']` is the list.) `kata.yml` puts it on `lb` at `/etc/haproxy/haproxy.cfg`, with `validate`, and a handler that restarts HAProxy. HAProxy is started and enabled. When you add a web server to the inventory, the door will know it.

## When you're stuck

- **`'shops' is undefined`**: the file must be called exactly like the group, in `group_vars/` beside the inventory.
- **`while scanning for the next token` / `found unacceptable key`**: a value that begins with `{{` needs quotes: `"{{ shop.name }}"`.
- **Empty lines or missing line breaks in the result**: `--diff` shows it. A line with only `{% %}` disappears.
- **`Destination /etc/... does not exist`** in the kata's `--check`: normal on an empty server.

## Sources

- [Ansible: templates](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_templating.html) and [handlers](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_handlers.html)
- [Jinja: template designer documentation](https://jinja.palletsprojects.com/en/stable/templates/)
