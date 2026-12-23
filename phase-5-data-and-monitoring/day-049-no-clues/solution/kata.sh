#!/usr/bin/env bash
# Kata: Ghost Hunter. "PID MEGABYTES COMMAND" for every open, deleted file over 1 MB, the largest first. Run as root.
lsof -nP +L1 2> /dev/null | awk '$7 > 1048576 {print $2, int($7 / 1048576), $1}' | sort -k 2,2nr
