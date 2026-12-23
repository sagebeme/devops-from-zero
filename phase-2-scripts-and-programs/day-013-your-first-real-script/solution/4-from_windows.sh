#!/usr/bin/env bash
# Remove the Windows line endings from the file named by the first argument.
sed -i 's/\r$//' "$1"
