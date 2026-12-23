# Day 55: Read It in Puppet

## The brief

You've applied for a job, and they answer: "We use Puppet." It's older than Ansible, and many large companies have thousands of lines of it. You needn't become an expert. You need to read it, repair it, and know what's different. An hour is enough, because the idea is one you already have.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 55`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

A Puppet file is a **manifest** and ends in `.pp`. It's made of **resources**, the same thing as Ansible's tasks:

```puppet
file { '/etc/motd':
  ensure  => file,
  content => "Welcome\n",
  mode    => '0644',
  require => Package['nginx'],
}
```

| Ansible | Puppet |
|---|---|
| task, module | resource, type (`file`, `package`, `service`, `user`, `exec`) |
| `state: present` | `ensure => present` (or `installed`, `file`, `directory`, `link`, `running`) |
| `notify: handler` | `notify => Service['nginx']`, or from the other side `subscribe => File['...']` |
| `command` | `exec`, with `unless` or `onlyif` |
| role | module, class |
| `--check --diff` | `--noop --show_diff` |

**What's really different:**

- **Order.** Ansible goes from top to bottom. Puppet works out an order from `require`, `before`, `notify` and `subscribe`. (Resources without any go in the order they're written. Don't rely on it: say what depends on what.)
- **Who calls whom.** Ansible logs in to the servers when *you* run it. In a usual Puppet setup, a program on each server, the agent, asks a central server every 30 minutes, and repairs drift by itself.
- A resource's type is written small when you make one, `file { ... }`, and **with a capital when you point to one**, `File['/etc/motd']`.

```bash
puppet parser validate FILE.pp       # only the grammar
puppet-lint FILE.pp                  # style
sudo puppet apply --noop FILE.pp     # what would change?
sudo puppet apply FILE.pp            # on this machine, without a central server
```

**Which Puppet?** Since 2025 the company behind it publishes its ready-made packages only under its own licence. The community carries on with the free code, under the name **OpenVox**. The language is the same. The lab uses Ubuntu's own free package, Puppet 8.

## Steps

```bash
./lab start 55
./lab shell
```

1. Read `given.pp`. Then answer in `answers.txt`:
   - `packages=` how many packages does it install?
   - `restart_when=` which file's change restarts Nginx? (the path)
   - `order=` which comes first: `user` or `folder`?
   - `every_run=` which resource does something on *every* run, though it shouldn't? (its title)
2. `broken.pp` has three mistakes. Repair it in place: after `sudo puppet apply broken.pp` there's a user `otieno`, a folder `/srv/till` that's his with mode `0750`, and a file `/srv/till/README` with one line, `Saturday till`.
3. `site.pp`: Day 52's playbook, translated. Package `nginx`; `/etc/nginx/sites-available/duka` with the content of `/work/duka.conf` (`source => '/work/duka.conf'`); a link in `sites-enabled`; `/var/www/html/index.html` with `<h1>Karibu</h1>`; and the service running and enabled, restarted when the site's settings change.
4. `./lab test 55`

## The kata: Once Is Enough

In `kata.pp`: an `exec` that runs `openssl rand -hex 16 > /etc/duka-token`, only if the file isn't there yet, and a `file` resource that makes sure it's `0600` and root's. The second run changes nothing.

## When you're stuck

- **`Could not find dependency File[...]`**: the title in `require` must be exactly the other resource's title.
- **`Duplicate declaration`**: two resources with the same type and title. Each may exist once.
- **`'openssl' is not qualified and no path was specified`**: `path => ['/usr/bin', '/bin']`.
- **How do I see if something changed?** `--detailed-exitcodes`: 0 means nothing changed, 2 means something did, 4 and 6 mean errors.

## Sources

- [Puppet 8: the language](https://help.puppet.com/core/current/Content/PuppetCore/puppet_language.htm)
- [OpenVox](https://voxpupuli.org/openvox/)
- [puppet-lint](https://github.com/puppetlabs/puppet-lint)
