#!/usr/bin/env bash
# Make an Ed25519 key at ~/.ssh/duka, no passphrase, comment amina@duka, no questions. Leave an existing key alone.
if [[ ! -f ~/.ssh/duka ]]; then
  ssh-keygen -q -t ed25519 -N '' -C amina@duka -f ~/.ssh/duka
fi
