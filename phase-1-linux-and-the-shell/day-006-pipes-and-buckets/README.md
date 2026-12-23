# Day 6: Pipes and Buckets

## The brief

At closing time someone copies the day's takings from the screen into a notebook. It takes ten minutes and there's usually a mistake. A command's output doesn't have to go to the screen: you can pour it into a file, or straight into another command. This one idea is why Linux has hundreds of small tools instead of a few enormous ones.

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 6`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

Every program has three channels:

| Channel | Number | Normally | For |
|---|---|---|---|
| standard input | 0 | your keyboard | what it reads |
| standard output | 1 | your screen | its results |
| standard error | 2 | your screen | its complaints |

```bash
date > closing.txt          # output into a file. REPLACES what was in it
date >> closing.txt         # output added to the end of a file
sort < names.txt            # input from a file
ls /nope 2> errors.txt      # only the complaints go to the file
ls /nope 2> /dev/null       # throw the complaints away. /dev/null is a bin with no bottom
./job > all.txt 2>&1        # results and complaints into one file
ls | wc -l                  # a pipe: the output of ls becomes the input of wc
date | tee closing.txt      # to the screen AND a file; -a adds to the end
echo "Closed" >&2           # print a complaint of your own
```

- **`>` empties the file before the command even starts.** So `sort list.txt > list.txt` leaves you with an empty file. Write to a new name, then move it.
- Read `2>&1` as "send channel 2 to wherever channel 1 goes *now*". Order matters: put it after the `> file`.
- Why two channels for output? So results can go down a pipe while you still see the errors.
- **`sudo echo hi > /etc/file` fails.** Your own shell opens the file, before `sudo` starts. Use `echo hi | sudo tee /etc/file`.

## Steps

```bash
./lab start 6
./lab shell
/srv/duka/till             # the till's program: it prints sales, and complains about bad ones
```

1. `0-save_the_takings.sh`: run `/srv/duka/till` and save its results in `~/takings.txt`, replacing yesterday's. Complaints should still reach the screen.
2. `1-add_a_line.sh`: add the line `Closed by Amina` to the end of `~/diary.txt`.
3. `2-only_complaints.sh`: run the till, save only its complaints in `~/complaints.txt`, and show nothing.
4. `3-everything_together.sh`: run the till, and save results and complaints in one file, `~/full.log`.
5. `4-screen_and_file.sh`: run the till and show the results on the screen while also adding them to the end of `~/history.txt`.
6. `./lab test 6`

## The kata: How Many Sales?

In `kata.sh`, print only the number of sales the till made, with no complaints on the screen. One line: the till, its complaints thrown away, and a pipe.

## When you're stuck

- **The file only has the last line**: you used `>` where you needed `>>`.
- **`ambiguous redirect`**: there's a space or an empty variable where the file name should be.
- **The complaints aren't in `full.log`**: `2>&1 > file` is the wrong way round.
- **Something still shows on the screen in task 3**: the results need somewhere to go too.

## Sources

- [Bash manual: redirections](https://www.gnu.org/software/bash/manual/bash.html#Redirections)
- [Bash manual: pipelines](https://www.gnu.org/software/bash/manual/bash.html#Pipelines)
