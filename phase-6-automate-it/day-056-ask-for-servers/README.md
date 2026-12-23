# Day 56: Ask for Servers

## The brief

Ansible looks after what's *on* a server. But who made the server? Somebody clicked through a cloud company's website, and nobody remembers which boxes they ticked. **OpenTofu** does for servers, networks and firewalls what Ansible does for files: you describe what should exist, and it makes it. (It's the free continuation of **Terraform**. The language and the commands are the same: `terraform plan`, `tofu plan`.) Today you learn it without a cloud, on things that cost nothing: files and random values.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 56`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```hcl
terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.9"
    }
  }
}

resource "local_file" "hello" {
  filename        = "${path.module}/out/hello.txt"
  content         = "Karibu\n"
  file_permission = "0644"
}
```

- **A provider** is a plug-in that knows one kind of thing: files, a cloud, a DNS company. `~> 2.9` means "2.9 or newer, but not 3".
- **A resource** is one thing that should exist: a type, your name for it, its settings.
- You point to another resource with `TYPE.NAME.PROPERTY`: `random_password.token.result`. That's also how OpenTofu knows what to make first.

```bash
tofu init       # fetch the providers (needs internet)
tofu fmt        # tidy the layout
tofu validate   # does it make sense?
tofu plan       # what would happen? Nothing happens
tofu apply      # do it, after asking you
tofu destroy    # remove everything it made
```

**Read the plan like a contract.** `+` makes, `~` changes, `-` removes, and `-/+` **removes and makes again**. For a file that's harmless. For a database server it's the end of your data. Never say `yes` to a plan you haven't read to the last line, `Plan: 1 to add, 0 to change, 0 to destroy`.

OpenTofu writes what it made in `terraform.tfstate`, **the state**. That's its memory. Without it, it doesn't know that anything is its own. More tomorrow.

## Steps

```bash
./lab start 56
./lab shell
cp -r /work/. ~/tofu/ && cd ~/tofu        # again after each change: the state in ~/tofu stays
```

In `main.tf`, with the providers `hashicorp/local` and `hashicorp/random`:

1. a `random_password` called `token`: 32 characters, no special ones
2. a `local_file` called `inventory`: `out/inventory.yml`, mode `0644`, an Ansible inventory with the group `web` and the hosts in the list `var.web_servers`. The function `yamlencode` turns a value into YAML: `yamlencode({ web = { hosts = { for name in var.web_servers : name => {} } } })`
3. a `local_sensitive_file` called `env`: `out/duka.env`, mode `0600`, with `DUKA_TOKEN=` and the token
4. a `variable "web_servers"`, a list of strings, by default `["web-01", "web-02"]`
5. an `output "inventory_file"` with the file's name
6. Plan, apply, and apply again: `No changes`. Add a server with `tofu plan -var 'web_servers=["web-01","web-02","web-03"]'`. What happens to the token? Why?
7. `./lab test 56`

## The kata: In Step?

In `kata.sh`: the argument is a folder in which OpenTofu has been applied. Print `in step` and end with 0 if reality matches the code; `drift` and 1 if not; and `error` and 2 if the plan can't be made. (`tofu plan -detailed-exitcode` has three answers.) This is what you'd run every night.

## When you're stuck

- **`Inconsistent dependency lock file` / `provider not available`**: `tofu init` again.
- **`Reference to undeclared resource`**: `TYPE.NAME`, both, spelled the same.
- **`Failed to query available provider packages`**: no internet.
- **The plan wants to replace the file for a small change**: a `local_file` can't be changed, only made again. In a provider's documentation, look for "forces replacement".

## Sources

- [OpenTofu: the language](https://opentofu.org/docs/language/) and [commands](https://opentofu.org/docs/cli/commands/)
- Providers: [local](https://search.opentofu.org/provider/hashicorp/local/latest), [random](https://search.opentofu.org/provider/hashicorp/random/latest)
