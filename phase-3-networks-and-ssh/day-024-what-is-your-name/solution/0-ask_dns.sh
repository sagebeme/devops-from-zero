#!/usr/bin/env bash
# Print the IPv4 address DNS gives for the name in the first argument, and nothing else.
dig +short A "$1"
