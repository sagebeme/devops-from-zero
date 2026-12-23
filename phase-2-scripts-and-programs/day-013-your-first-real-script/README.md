# Day 13: Your First Real Script

## The brief

You've been putting commands in files for two weeks. Now Wanjiru wants to use yours, on another server, and the first one fails with this:

```
bash: ./open.sh: cannot execute: required file not found
```

The file is right there! The script was written on Windows, and Windows ends each line with an extra invisible character. Today you learn the parts that turn a list of commands into a proper script: the first line, the exit code, a tool that finds mistakes for you, and the Windows trap.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 13`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

```bash
#!/usr/bin/env bash
# Say what the script does, in one line.
echo "Duka Letu is open"
exit 0
```

- **The first line, the shebang** (`#!`), tells Linux which program should run the file. With it and the execute permission, `./open.sh` works.
- **The exit code** is a number every command leaves behind when it ends: `0` means it worked, anything else means it failed. The last one is in `$?`. Other tools decide what to do from it: `&&`, `||`, systemd, Ansible, GitHub Actions. **A script that fails must not end with 0.**

```bash
grep -q sugar list.txt     # -q: quiet, just the exit code
echo $?                    # 0 found, 1 not found
exit 3                     # end the script now with code 3
test -f list.txt           # 0 if the file exists. [ -f list.txt ] is the same thing
```

- **ShellCheck** reads a script and points at mistakes before they hurt: `shellcheck open.sh`. Each message has a code like `SC2086` with a page that explains it. From today, every script you write should pass it.
- **Line endings.** Linux ends a line with one character, `LF`. Windows uses two, `CR` and `LF`. The shebang then asks for a program called `bash` + `CR`, which doesn't exist.

```bash
file open.sh               # "with CRLF line terminators" gives it away
cat -A open.sh             # shows the CR as ^M, and the line's end as $
sed -i 's/\r$//' open.sh   # remove it
```

  The lasting fix is a file called `.gitattributes` in your repository with `* text=auto eol=lf`, so Git always keeps LF. This course has one.

## Steps

```bash
./lab start 13
./lab shell
~/open.sh; file ~/open.sh
```

1. `0-hello.sh`: a script with a shebang that prints `Duka Letu is open`.
2. `1-have_we_got.sh`: the first argument is an item. End with code `0` if `~/stock.txt` has exactly that line, `1` if not, and print nothing either way. (`grep -x` matches whole lines, `-F` treats the text as plain text, not a pattern.)
3. `2-needs_a_file.sh`: if the file named by the first argument isn't there, print a message on standard error and end with code `3`. If it is, print its number of lines.
4. `3-fix_me.sh`: it's already written, and it's bad. Run `shellcheck /work/3-fix_me.sh` in the lab, look up each code, and fix the script until ShellCheck is silent.
5. `4-from_windows.sh`: remove the Windows line endings from the file named by the first argument.
6. `./lab test 13`

## The kata: And, Or

In `kata.sh`, using only `&&` and `||` (no `if`), run `/srv/duka/health`. If it works print `shop is up`, if it fails print `shop is down`, and in both cases end with code 0.

## When you're stuck

- **`cannot execute: required file not found`**: the file has Windows endings, or the shebang has a typo.
- **`Permission denied`** with `./`: `chmod +x` it. Or start it with `bash`.
- **`$?` is always 0**: something ran in between, even an `echo`. Look at it right after the command.
- **`1-have_we_got.sh` finds `milk` when only `milk powder` is on the list**: `-x`.

## Sources

- [ShellCheck](https://www.shellcheck.net/) and its [wiki of codes](https://www.shellcheck.net/wiki/)
- [Bash manual: exit status](https://www.gnu.org/software/bash/manual/bash.html#Exit-Status)
- [Git: gitattributes](https://git-scm.com/docs/gitattributes)
