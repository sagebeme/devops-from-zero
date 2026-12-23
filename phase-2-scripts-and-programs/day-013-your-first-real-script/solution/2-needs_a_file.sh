#!/usr/bin/env bash
# If the file named by the first argument isn't there, complain on standard error and end with code 3.
# If it is, print its number of lines.
test -f "$1" || { echo "No such file: $1" >&2; exit 3; }
wc -l < "$1"
