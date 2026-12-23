# Day 57: The Memory and the Mould

## The brief

Today you describe real servers at a real cloud company, and you don't pay for them. The code is complete, but it runs only against a pretend cloud, which is also how careful teams try their code before it touches anything.

**Paid or needs an account:** `tofu apply` with this code and a real API key rents servers, and they cost money until you `destroy` them. Nothing today asks you to do that. **Not tested:** this course never ran it against the real cloud, where names of sizes and systems (`cx23`, `ubuntu-26.04`) can change. `tofu test` with a pretend cloud is free.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 57`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

**The state** is OpenTofu's memory: "the thing I call `web` is server number 4711". Three rules:

- **It contains secrets in plain text**, such as yesterday's token. Never in Git.
- **It exists once.** If two people have two copies, each will undo the other's work. Teams keep it in shared storage with a lock (a "remote backend").
- **Lose it, and you've lost the connection**: OpenTofu would make everything a second time.

What does belong in Git: the `.tf` files and `.terraform.lock.hcl`, which remembers the providers' exact versions.

**A variable** can refuse nonsense:

```hcl
variable "admin_address" {
  type = string
  validation {
    condition     = can(cidrhost(var.admin_address, 0))
    error_message = "Write a network, such as 197.248.0.7/32."
  }
}
```

**A module** is a mould: a folder of `.tf` files with variables going in and outputs coming out. You use it as often as you like:

```hcl
module "web" {
  source   = "./modules/server"
  for_each = toset(var.web_servers)        # one for each name
  name     = each.key
}
```

Then `module.web["web-01"].address` is an output of one of them. Use `for_each` with names, not `count` with numbers: with numbers, removing the first server moves all the others up by one, and OpenTofu would rebuild them.

## Steps

```bash
./lab start 57
./lab shell
cp -r /work/. ~/tofu/ && cd ~/tofu
tofu init
tofu test                         # your code, against the pretend cloud in shop.tftest.hcl
```

The cloud is Hetzner (provider `hetznercloud/hcloud`), because its code is short. AWS, Azure and Google work the same way with other names. `versions.tf` and the tests in `shop.tftest.hcl` are given.

1. `modules/server/main.tf`: variables `name` and `firewall_id` (a number), and `size` with the default `cx23`. One `hcloud_server` called `this` with that name, `server_type`, `image = "ubuntu-26.04"`, `location = "nbg1"`, `firewall_ids`, and the label `project = "duka"`. An output `address`: the server's `ipv4_address`.
2. `variables.tf`: `web_servers` (a list, default `web-01` and `web-02`) and `admin_address`, with no default and the check above. It may also not be `0.0.0.0/0`: that would be everybody.
3. `main.tf`: an `hcloud_firewall` called `web`, letting in TCP 80 and 443 from everywhere (`["0.0.0.0/0", "::/0"]`) and 22 only from `var.admin_address`. And the module, once for each name.
4. `outputs.tf`: `addresses`, a map from name to address.
5. `.gitignore`: the state, its backups, and `.terraform/`.
6. `./lab test 57`

## The kata: A New Name, the Same Thing

A colleague called a resource `random_pet.thing`. You'd like `random_pet.shop_name`. If you just rename it, the plan says `1 to add, 1 to destroy`, because OpenTofu knows it only by its name. With a real database, that would be a very bad day. In `kata/main.tf`, rename it, and tell OpenTofu with a `moved` block:

```hcl
moved {
  from = TYPE.OLD
  to   = TYPE.NEW
}
```

## When you're stuck

- **`Module not installed`**: after adding a module, `tofu init` again.
- **`Unsupported attribute`** on a module: it only shows what it has an `output` for.
- **`a number is required`**: an `id` is text here. `tonumber(...)`, or let `firewall_id` have the type `number` and OpenTofu converts it.
- **`for_each` on a list**: `toset(...)`.

## Sources

- [OpenTofu: state](https://opentofu.org/docs/language/state/), [modules](https://opentofu.org/docs/language/modules/) and [tests](https://opentofu.org/docs/cli/commands/test/)
- [The hcloud provider](https://search.opentofu.org/provider/hetznercloud/hcloud/latest)
