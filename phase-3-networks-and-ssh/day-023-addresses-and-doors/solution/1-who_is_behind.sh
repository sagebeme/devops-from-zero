#!/usr/bin/env bash
# Print the name of the program listening on the TCP port given as the first argument.
sudo ss -tlnpH "sport = :$1" | cut -d'"' -f2 | sort -u
