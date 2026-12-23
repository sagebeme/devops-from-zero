# Day 51: Write It Down

## The brief

Tuesday's outage had a second cause: a setting was changed on the live server, and nobody could say what it was before, who changed it, or why. Today the server's settings move into **Git**, a program that remembers every version of a folder. The folder becomes the truth, and the server is made to match it. Everything in this phase rests on that turn.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 51`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

A folder that Git watches is a **repository** ("repo"). A **commit** is a saved step, with a message that says why:

```bash
git init                          # start watching this folder
git status                        # what's changed since the last commit?
git diff                          # ...line by line
git add files/                    # these changes go in the next commit
git commit -m "Raise the upload limit to 5 MB: photos of receipts were refused"
git log --oneline                 # the history
git show 1a2b3c4                  # one step
git revert --no-edit HEAD         # undo the last commit, by adding one that does the opposite
```

- **The message says why.** *What* changed is in the diff.
- **`revert` keeps the history**: both the mistake and the repair stay visible.
- **Secrets never go in.** Whoever has the repo has every version of it, so deleting the file later doesn't help. `.gitignore` lists what Git must overlook.

If the settings are in Git, two questions have simple answers. *Does the server match?* Compare. *It doesn't?* Somebody changed it by hand. That's called **drift**.

`cmp -s A B` says (by its exit status) whether two files are the same.

## Steps

```bash
./lab start 51
./lab shell
```

The server runs Nginx, with its site in `/etc/nginx/sites-available/duka`.

1. `1-start-repo.sh`: the argument is a folder. Make a repo there, with the server's file at `files/etc/nginx/sites-available/duka` (the same path as on the server, under `files/`), a `.gitignore` for `*.env` and `*.key`, and a first commit. If there's a repo already, change nothing.
2. `2-deploy.sh`: the argument is the repo's folder. For every file in `files/` that differs from the server's: print its path (`/etc/...`) and put it in place. Only if something changed: check Nginx's settings and reload. If the check fails, end with an error and don't reload.
3. `2-deploy.sh --check FOLDER` prints the same paths and changes nothing. It ends with 1 if there's drift.
4. `./lab test 51`

Try it: change the file on the server by hand, and let `--check` catch you.

## The kata: Undo

In `kata.sh`: the argument is the repo's folder. Undo the last commit with `git revert`, and bring the server back with your `2-deploy.sh`.

## When you're stuck

- **`Author identity unknown`**: `git config --global user.name "..."` and `user.email`. In the lab that's done.
- **Paths with `files` in front**: `${file#"$repo/files"}` cuts it off (Day 14).
- **`git revert` opens an editor**: `--no-edit`.
- **`nothing to commit`** makes `git commit` fail, and `set -e` ends your script.

## Sources

- [Pro Git, the book](https://git-scm.com/book/en/v2) (free), chapters 1 and 2
- [git revert](https://git-scm.com/docs/git-revert)
- [The Twelve-Factor App: config](https://12factor.net/config)
