#!/usr/bin/env bash
# Unpack the .tar.gz in the first argument in a temporary folder, and print how many files are in it.
# Always remove the temporary folder. A broken archive must fail.
set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tar -xzf "$1" -C "$work"
find "$work" -type f | wc -l
