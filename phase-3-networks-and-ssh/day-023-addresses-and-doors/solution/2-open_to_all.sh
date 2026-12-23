#!/usr/bin/env bash
# Print the port numbers anyone can reach over IPv4 (0.0.0.0 or *), sorted by number, each once.
ss -tlnH | awk '$4 ~ /^(0\.0\.0\.0|\*):/ {sub(/.*:/, "", $4); print $4}' | sort -nu
