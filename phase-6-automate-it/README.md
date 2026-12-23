# Phase 6: Automate it

You stop setting up servers by hand. You write down what you want, and a program makes it so.

**You learn:** Git, Ansible, secrets, reading Puppet, OpenTofu.

**It ends with:** every server deleted, and rebuilt with one command.

## The days

| Day | The job | What it teaches |
|---|---|---|
| 51 | [Write It Down](day-051-write-it-down/README.md) | server settings in Git, going back, finding drift |
| 52 | [Say What You Want](day-052-say-what-you-want/README.md) | the first Ansible playbook, running it twice |
| 53 | [Fill In the Blanks](day-053-fill-in-the-blanks/README.md) | templates, variables, handlers, checking before reloading |
| 54 | [Secrets and Boxes](day-054-secrets-and-boxes/README.md) | roles, and secrets with Ansible Vault |
| 55 | [Read It in Puppet](day-055-read-it-in-puppet/README.md) | reading Puppet, for a job that uses it |
| 56 | [Ask for Servers](day-056-ask-for-servers/README.md) | infrastructure as code with OpenTofu (Terraform's free sibling) |
| 57 | [The Memory and the Mould](day-057-the-memory-and-the-mould/README.md) | state, variables and modules |
| 58 | [Project: From Nothing](day-058-project-from-nothing/README.md) | all of it, from empty servers |

## Working on it

```bash
./lab start 51      # the day's practice servers
./lab shell        # go in (exit brings you back)
./lab test 51       # check your work
./lab stop         # clear up
```

Days 51 to 54 and 58 work from `control-01`. Inside it, `play` runs your playbook. Days 56 and 57 download OpenTofu's plugins from the internet. Hetzner's cloud is only shown there, and marked **Not tested**.

How a day works, and how to set up your laptop, is in the [main README](../README.md).

## More to read

- [Ansible: getting started](https://docs.ansible.com/ansible/latest/getting_started/index.html): the official way in.
- [OpenTofu: introduction](https://opentofu.org/docs/intro/): the same for OpenTofu.
