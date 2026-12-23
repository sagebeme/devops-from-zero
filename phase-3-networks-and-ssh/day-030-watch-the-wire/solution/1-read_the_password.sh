#!/usr/bin/env bash
# Print the user name and password in the recording named by the first argument, like name:password, once.
tcpdump -n -A -r "$1" 2> /dev/null | grep -oE 'Authorization: Basic [A-Za-z0-9+/=]+' | head -n 1 | awk '{print $3}' | base64 -d
echo
