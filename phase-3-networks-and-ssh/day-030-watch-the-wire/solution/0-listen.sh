#!/usr/bin/env bash
# Record port 80 for 4 seconds into /tmp/web.pcap, then end with code 0.
sudo timeout 4 tcpdump -i any -w /tmp/web.pcap port 80
[[ $? -eq 124 ]]
