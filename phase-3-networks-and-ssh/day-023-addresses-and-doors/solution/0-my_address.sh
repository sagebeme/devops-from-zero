#!/usr/bin/env bash
# Print this server's IPv4 address on eth0, without the /16.
ip -4 -br addr show eth0 | awk '{print $3}' | cut -d/ -f1
