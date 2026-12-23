#!/usr/bin/env bash
# Remove the rule that allows 9999/tcp.
sudo ufw delete allow 9999/tcp
