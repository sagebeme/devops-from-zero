#!/usr/bin/env bash
# Put ~/.ssh/duka.pub on the server named by the first argument, going in with ~/.ssh/old_key.
ssh-copy-id -f -i ~/.ssh/duka.pub -o IdentityFile=~/.ssh/old_key -o StrictHostKeyChecking=accept-new "$1"
