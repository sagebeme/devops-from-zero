# Day 1: Your First Server

## The brief

Duka Letu is a small grocery shop in Nakuru, made up for this course, and it's about to go online. You've been asked to look after its computer. That computer is a **server**: a machine that waits for requests from other machines and answers them. It has no screen, no mouse and no icons. You talk to it by typing.

Before you change anything on a server, you look around. Today you find out where you are, what's there, and who the server thinks you are.

## Before you start: make your server

Your laptop doesn't have a folder `/srv/duka`, a user `amina` or a shop. They're in a **practice server**: a small, separate Linux computer that runs inside your laptop. You make it with one command, and you can throw it away whenever you like. Today's commands belong in there: on your laptop, `ls /srv/duka` only says `No such file or directory`.

1. **Once only:** [set up your laptop](../../README.md#setting-up). That gets you Docker, which runs the server, and the course's folder.
2. Open a terminal and go into the course's folder. If you unpacked it in your home folder:

```bash
cd ~/devops-from-zero
```

3. Make the server. The very first time this downloads about 460 MB and takes a few minutes. After that it takes seconds. It has worked when you read `Day 1 is ready.`

```bash
./lab start 1
```

4. Go inside:

```bash
./lab shell
```

The start of the line now says `amina@web-01`. That's how you always know where you are: **`amina@` means the practice server, your own name means your laptop.** You're Amina, and the server is called `web-01`. Somebody has already put the shop's files in it, in `/srv/duka`.

Type `exit` to come back to your laptop. `./lab shell` takes you in again, and `./lab stop` removes the server when you've finished for the day. Your answers are on the laptop, so they stay.

## What you'll use

The window you type into is the **terminal**. The program inside it that reads your line and runs it is the **shell** (yours is called Bash). A line you type is a **command**.

```bash
pwd                 # print working directory: "which folder am I in?"
ls                  # list what's in this folder (nothing yet: your home is empty)
ls /srv/duka        # list what's in another folder
ls -l /srv/duka     # -l: long form, with size, owner and date
ls -a /srv/duka     # -a: all, including names that start with a dot
cd /srv/duka        # change directory: go there
cd ..               # go up one folder
cd                  # go home
file /srv/duka/notice.txt    # say what kind of file it is
```

- Everything on Linux hangs from one folder called `/`, the **root** folder. `/srv/duka` means "start at `/`, go into `srv`, then into `duka`". That address is a **path**.
- A path that starts with `/` works from anywhere. A path that doesn't, like `duka/stock`, starts from the folder you're in.
- Things starting with `-` are **options**: they change how a command behaves. You can join short ones: `ls -la`.
- Names starting with a dot are **hidden**. Settings live there, so you'll often need `-a`.
- Your **home folder** is where your own files live. Its short name is `~`.
- A **script** is a text file of commands, run from top to bottom. Lines starting with `#` are notes for people; the shell skips them.

## Steps

**Safe:** you can't harm your laptop from inside the practice server.

1. Look around first. In the server (`amina@web-01`), type each command from "What you'll use" and read what comes back. Leave with `exit`.
2. On your **laptop**, open the `starter/` folder in any text editor and write each answer as one or two commands:
   - `0-where_am_i.sh`: print the folder you're in.
   - `1-look_in_the_shop.sh`: list everything in `/srv/duka`, hidden files too, in the long form.
   - `2-go_to_stock.sh`: go into `/srv/duka/stock`, print where you are, then list what's there.
   - `3-what_is_this.sh`: `/srv/duka/delivery` has no ending like `.txt`. Say what kind of file it is.
3. Try a script inside the server (`./lab shell`). Your `starter/` folder appears there as `/work`:

```bash
bash /work/0-where_am_i.sh
```

4. Back on the laptop, check everything: `./lab test 1`

## The kata: Name Badge

In `kata.sh`, print your user name, an `@`, and the server's name, on one line: `amina@web-01`. The commands `whoami` and `hostname` give you the two halves. `echo` prints text, and `$(command)` is replaced by what that command prints. Your script has to work on a server with any name.

## When you're stuck

- **`No such file or directory`**: does the line start with `amina@web-01`? If not, you're still on your laptop: `./lab shell`. If it does, the path is wrong. `srv/duka` without the first `/` means "in the folder I'm in now".
- **`cd` seems to do nothing after the script ends**: right. A script runs in its own shell, so when it ends you're back where you were. Inside the script the `cd` did work.
- **`./lab: No such file or directory`**: run it on the laptop, in the course's main folder, not inside the server.
- **The kata prints on two lines**: use one `echo` with both parts inside it, not two commands.

## Sources

- [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html): the shell
- [Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html): what each top folder is for
