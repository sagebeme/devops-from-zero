#!/usr/bin/env bash
# Send the first argument as one UDP message to web-02, port 5140.
echo "$1" | nc -u -w 1 web-02 5140
