# Day 2: Moving Day

## The brief

Whoever set up Duka Letu's server dropped every file into one folder: photos, price lists, and drafts nobody needs. Today you tidy up. You'll also meet the command that has ruined more afternoons than any other: `rm`, which deletes for good. There's no recycle bin on a server.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 2`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
mkdir photos                 # make a folder
mkdir -p site/photos/big     # -p: make the folders in between too, and don't complain if they exist
cp prices.txt prices.bak     # copy a file
cp -r site site-old          # -r: a folder and everything in it
mv logo.png photos/          # move a file into a folder
mv teh.txt the.txt           # rename: moving to a new name
rm draft.txt                 # delete a file, for good
rm -r old/                   # delete a folder and everything in it, for good
ln -s /srv/duka/site current # a symbolic link: a signpost that points to another path
```

- **`*` means "anything".** `ls *.png` lists names that end in `.png`. The shell swaps `*.png` for the matching names *before* the command runs. These patterns are called **globs**.
- **So look before you delete.** Run `ls *.tmp`, read the list, then change `ls` to `rm`. Same pattern, no surprises.
- `cp` and `mv` replace a file that's already there **without asking**. Add `-i` to be asked first, or `-n` to never replace.
- A **symbolic link** is a small file that says "the real thing is over there". Day 63 uses one to switch the shop to a new version in an instant.

## Steps

**Careful:** `rm -r` on the wrong folder can destroy a real computer's files. Practise in the lab, and read the path twice every time.

```bash
./lab start 2
./lab shell
ls -R /home/amina/inbox      # -R: folders inside folders too
```

All of these work on `~/inbox`. Write them in `starter/`:

1. `0-make_folders.sh`: make `~/inbox/site/photos` and `~/inbox/site/prices`. Running it twice mustn't fail.
2. `1-back_up.sh`: copy the folder `~/inbox/paper` and everything in it to `~/inbox/paper-backup`.
3. `2-sort_photos.sh`: make `~/inbox/photos` if it isn't there, then move every `.png` in `~/inbox` into it.
4. `3-clear_drafts.sh`: delete only the files in `~/inbox` whose names end in `.tmp`.
5. `4-signpost.sh`: make a symbolic link `~/inbox/today` that points to `/home/amina/inbox/paper`.
6. `./lab test 2`

Spoiled your files? `./lab reset` gives you a clean server.

## The kata: One of Each

In `kata.sh`, make the folders `~/shop/2026/01` to `~/shop/2026/12` with **one** `mkdir` command. The shell expands `{1..3}` to `1 2 3`, and `{01..03}` to `01 02 03`. This is called **brace expansion**.

## When you're stuck

- **`cp: ... is a directory (not copied)`**: folders need `-r`.
- **`mkdir: ... File exists`**: add `-p`.
- **The link shows in red in `ls -l`**: it points to something that isn't there. Check the first path: `ln -s TARGET NAME`, target first.
- **`mv` renamed one file and lost another**: the destination folder didn't exist, so `mv` used that word as a new file name. End folder names with `/` and `mv` complains instead.

## Sources

- [GNU Coreutils manual](https://www.gnu.org/software/coreutils/manual/coreutils.html): `cp`, `mv`, `rm`, `mkdir`, `ln`
- [Bash manual: brace expansion](https://www.gnu.org/software/bash/manual/bash.html#Brace-Expansion)
