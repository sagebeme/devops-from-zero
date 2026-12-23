#!/usr/bin/env bash
# Usage: locked.sh COMMAND [ARGUMENTS...]. Run a command that isn't trusted, with as few rights as possible.
exec docker run --rm --network none --read-only --user 1000:1000 --cap-drop ALL --security-opt no-new-privileges \
  --memory 64m --pids-limit 50 alpine:3.23 "$@"
