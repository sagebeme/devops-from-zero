#!/usr/bin/env bash
# Print the name of the parent of the process whose PID is the first argument.
parent=$(ps -o ppid= -p "$1" | tr -d ' ')
ps -o comm= -p "$parent"
