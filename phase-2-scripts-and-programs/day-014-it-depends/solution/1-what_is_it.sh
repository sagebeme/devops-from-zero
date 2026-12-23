#!/usr/bin/env bash
# Print file, folder or missing for the path in the first argument.
if [[ -f "$1" ]]; then
  echo "file"
elif [[ -d "$1" ]]; then
  echo "folder"
else
  echo "missing"
fi
