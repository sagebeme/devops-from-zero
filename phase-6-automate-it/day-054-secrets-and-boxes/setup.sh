#!/usr/bin/env bash
# The practice vault's password. It opens nothing but this lab.
[ "$(hostname)" = control-01 ] || exit 0
echo "practice-vault-only" > /home/amina/.vault-pass
chown amina:amina /home/amina/.vault-pass
chmod 600 /home/amina/.vault-pass
