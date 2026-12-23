#!/usr/bin/env bash
# In ~/photos, rename every .jpeg to .jpg. If there are none, do nothing.
for photo in ~/photos/*.jpeg; do
  [[ -e "$photo" ]] || continue
  mv "$photo" "${photo%.jpeg}.jpg"
done
