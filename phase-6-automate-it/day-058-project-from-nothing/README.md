# Day 58: Project: From Nothing

## The brief

The question every company should be able to answer: *all our servers are gone. How long until we're open again?* At Duka Letu it used to be "a week, and Amina mustn't be ill". Today you delete every server and rebuild the whole shop, with its orders, with one command. This project is the last fifteen days put together.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 58`, and go in with `./lab shell control-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

What you have already:

```
                 lb-01  (HAProxy, port 80)
                /     \
          web-01       web-02   (the shop, port 8000)
                \     /
                 db-01  (MySQL, port 3306)
```

| Role | From | Its job |
|---|---|---|
| `firewall` | Days 29, 43 | port 22 from anywhere, one more port from certain machines only |
| `database` | Days 43, 44 | MySQL's settings, the shop's data from the backup, one user for each web server |
| `shop` | Day 54 | the program, its settings, its service |
| `door` | Day 53 | HAProxy, with the web servers from the inventory |

Three new things:

- **Facts.** Ansible asks each server about itself before the tasks run. `ansible_facts.default_ipv4.address` is its address, and `hostvars['web-01'].ansible_facts.default_ipv4.address` is another server's. But only if that one was asked, so `site.yml` starts with a play for `all`.
- **`register`** keeps a command's answer, and **`when`** decides if a task runs. Together they make a `command` safe to run again:

```yaml
- name: Is the shop's database there?
  ansible.builtin.command: mysql -N -e "SHOW DATABASES LIKE 'duka'"
  register: database_there
  changed_when: false

- name: The shop's data comes from the backup
  ansible.builtin.shell: mysql -e 'CREATE DATABASE duka' && mysql duka < /root/backup.sql
  when: database_there.stdout == ""
```

- **Give a role different values** in each play: `roles: [{ role: firewall, firewall_port: 3306, firewall_from: "{{ groups['web'] }}" }]`.

**Careful:** a playbook that loads a backup is dangerous if it loads it over newer orders. The `when` above is what stands between you and Day 44's accident. That's why a test checks it.

## Steps

```bash
./lab start 58
./lab shell control-01
```

All servers are empty. `backup.sql` has the shop's data from last night: 5 products, 7 orders. The inventory and `ansible.cfg` are given, and so are two templates in `roles/shop/templates/`.

1. `group_vars/all.yml`: `shop_db_password` and `shop_token`, encrypted with the vault (as on Day 54), and `shop_version: "1.0"`.
2. The four roles. Take what you wrote before. Don't start from an empty page: nobody does.
   - Nobody but the web servers reaches port 3306, and nobody but `lb-01` reaches 8000. Everyone reaches 80 on `lb-01`.
   - The shop's MySQL user may do what it could on Day 43, and no more.
3. `site.yml`: the plays, in the right order. What must be there before what?
4. `rebuild.sh`: runs `play site.yml`, then waits up to 60 seconds until `http://lb-01/readyz` answers, and prints `Open again after N seconds`. End with 1 if it doesn't open.
5. `./lab test 58`
6. Now for real: `./lab reset 58` deletes every server and starts empty ones. Run `rebuild.sh`. Write the number down. That's your **RTO** (Day 44), measured and not guessed.

## The kata: One at a Time

A new version must go out while customers are shopping. `kata.yml` runs the role `shop` for the group `web` with **`serial: 1`**: one server first, completely, and then the next. A customer who asks all the time must not see a single error.

Restarting isn't enough. HAProxy needs up to two seconds to notice that a server is gone, and sends customers there meanwhile. So for each server:

1. **Tell the door first.** HAProxy takes orders through a socket. Add `stats socket /run/haproxy-admin.sock mode 600 level admin` to the `global` part of its template. Then, on `lb-01`: `echo "set server shops/web-01 state maint" | sudo nc -U -N /run/haproxy-admin.sock`. (`maint` is maintenance.) In the playbook that's a `pre_tasks` task with `delegate_to: lb-01`: it's about `web-01`, and runs on `lb-01`.
2. Wait 2 seconds, so that customers who are inside can finish.
3. The role. Then, in `post_tasks`, `meta: flush_handlers`: the restart happens now, not at the end.
4. Wait until this server's `/readyz` gives a 200 (module `uri`, with `until`, `retries` and `delay`).
5. Tell the door `state ready`.

## When you're stuck

- **`'dict object' has no attribute 'default_ipv4'`**: that server wasn't asked for its facts. A first play with `hosts: all` and nothing else does it.
- **`ufw` always says "changed"**: `changed_when: "'Skipping' not in result.stdout"`, and turn the firewall on only if `ufw status` says it's off.
- **You locked yourself out**: port 22 first, then switch it on (Day 29).
- **MySQL refuses the shop**: which address does the user have? `SELECT user, host FROM mysql.user`.
- **The second run isn't `changed=0`**: `--diff` shows which task can't make up its mind.

## Sources

- [Ansible: facts](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_vars_facts.html), [conditionals](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_conditionals.html) and [rolling updates](https://docs.ansible.com/ansible/latest/playbook_guide/guide_rolling_upgrade.html)
- [Google SRE book: data integrity](https://sre.google/sre-book/data-integrity/)
