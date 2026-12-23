#!/usr/bin/env bash
# Usage: notes.sh VOLUME TEXT. Add TEXT to the notes in the volume, and print them all.
set -euo pipefail
docker run --rm -v "$1:/data" -e TEXT="$2" alpine:3.23 sh -c 'echo "$TEXT" >> /data/notes.txt; cat /data/notes.txt'
