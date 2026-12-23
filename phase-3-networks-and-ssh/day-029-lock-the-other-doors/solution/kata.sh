#!/usr/bin/env bash
# Kata: The Door List. Print the ports open to anyone over IPv4, one per line, sorted by number.
sudo ufw status | awk '$2 == "ALLOW" && $3 == "Anywhere" {sub(/\/.*/, "", $1); print $1}' | tr ',' '\n' | sort -n
