# Day 4: Who Can Read This?

## The brief

Otieno, who helps on Saturdays, can read the shop's wage list. He shouldn't. And the script that opens the shop won't run at all: `Permission denied`. Both are the same subject. Every file on Linux says who may read it, change it and run it, and today you learn to read those rules and set them.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 4`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```
-rwxr-x---  1 amina staff  52 Mar 1 07:00 open_shop.sh
 └┬┘└┬┘└┬┘    └─┬─┘ └─┬─┘
owner group others  owner group
```

- Every file has an **owner** (one user) and a **group** (a named set of users). Everyone else is **others**.
- Each of the three gets three **permissions**: `r` read, `w` write (change), `x` execute (run). A `-` means no.
- For a **folder**: `r` lets you list it, `w` lets you add and delete files in it, and `x` lets you go in. So deleting a file needs `w` on its *folder*, not on the file.

```bash
ls -l file                 # see them
ls -ld folder              # -d: the folder itself, not what's in it
chmod u+x open_shop.sh     # u owner, g group, o others, a all; + add, - remove, = set exactly
chmod o-rwx wages.txt
chmod 640 wages.txt        # the same thing with numbers
id otieno                  # which user and groups someone has
```

- **The numbers:** read is 4, write is 2, execute is 1. Add them up for each of the three. `640` is owner 4+2 (read, write), group 4 (read), others 0 (nothing).

| Number | Means | Use it for |
|---|---|---|
| `644` | everyone reads, owner writes | ordinary files |
| `600` | only the owner | private keys, passwords |
| `755` | everyone reads and runs, owner writes | scripts, folders |
| `750` | the owner, and the group can look and run | shared but not public |

- To run a script by its path (`./open_shop.sh`) it needs `x`. `bash open_shop.sh` only needs `r`, because then it's `bash` that runs, reading your file.
- **`chmod 777` is not a fix.** It lets every user and every hacked program on the server change the file. If something says "Permission denied", find out *who* needs *what*, and give them that.

## Steps

```bash
./lab start 4
./lab shell
ls -l ~/office
sudo -u otieno cat /home/amina/office/wages.txt    # run one command as Otieno. He can read it!
```

(`sudo` is tomorrow's subject.) Amina owns everything in `~/office`; its group is `staff`.

1. `0-make_it_run.sh`: let the owner run `~/office/open_shop.sh`, and change nothing else.
2. `1-hide_wages.sh`: `wages.txt`: the owner reads and writes, nobody else can do anything.
3. `2-share_rota.sh`: `rota.txt`: the owner reads and writes, the group reads, others nothing.
4. `3-lock_the_drawer.sh`: the folder `~/office/drawer`: the owner can do everything, the group can go in and look but not add or delete, others nothing.
5. `4-tidy_up.sh`: in `~/office/archive` and every folder inside it, folders should be `755` and files `644`. (`chmod -R u=rwX,go=rX` does it: the capital `X` gives execute only to folders, and to files that already had it.)
6. `./lab test 4`

## The kata: Say It in Numbers

In `kata.sh`, print the permissions of the file named by the first argument, as numbers only: `640`. A script's first **argument** (the word after its name) is `"$1"`. Look for the format option in `man stat`.

```bash
bash /work/kata.sh ~/office/rota.txt
```

## When you're stuck

- **`Operation not permitted`**: only a file's owner (or root) may use `chmod` on it.
- **Task 1 fails on "nothing else"**: `chmod 755` changed the group's and others' permissions too. Use the letters: `u+x`.
- **Otieno still can't read a file with `644`**: he also needs `x` on every folder on the way to it.
- **The test says files in the archive can be run**: you used a small `x` in the `-R` command.

## Sources

- [GNU Coreutils: file permissions](https://www.gnu.org/software/coreutils/manual/coreutils.html#File-permissions)
- [chmod(1) manual page](https://man7.org/linux/man-pages/man1/chmod.1.html)
