#!/usr/bin/env bash
# Print only the PID of the process using the most CPU.
ps -e -o pid= --sort=-%cpu | head -n 1
