#!/usr/bin/env bash
# For each server named in the arguments, print "NAME: " and what hostname says there, or "NAME: unreachable".
for name in "$@"; do
  answer=$(ssh -o BatchMode=yes -o ConnectTimeout=3 -o StrictHostKeyChecking=accept-new "$name" hostname 2> /dev/null) ||
    answer="unreachable"
  echo "$name: $answer"
done
