#!/usr/bin/env bash
# Print how many connections were started in the recording named by the first argument.
tcpdump -n -r "$1" 'tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn' 2> /dev/null | wc -l
