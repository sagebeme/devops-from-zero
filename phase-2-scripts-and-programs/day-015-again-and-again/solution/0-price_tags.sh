#!/usr/bin/env bash
# Print "Tag: X" for each argument.
for item in "$@"; do
  echo "Tag: $item"
done
