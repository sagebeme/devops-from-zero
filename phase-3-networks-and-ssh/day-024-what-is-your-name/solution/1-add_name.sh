#!/usr/bin/env bash
# Arguments: address, name. Add them to /etc/hosts, unless the name is already there.
if ! grep -qwF -- "$2" /etc/hosts; then
  echo "$1 $2" | sudo tee -a /etc/hosts > /dev/null
fi
