#!/usr/bin/env bash
# Print how many TCP connections are established to port 8000 from this server.
ss -Htn state established '( dport = :8000 )' | wc -l
