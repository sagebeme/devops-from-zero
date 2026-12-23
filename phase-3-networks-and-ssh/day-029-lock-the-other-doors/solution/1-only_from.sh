#!/usr/bin/env bash
# Allow the address in the first argument, and only it, to reach TCP port 8000.
sudo ufw allow from "$1" to any port 8000 proto tcp
