#!/usr/bin/env bash
# Kata: Reload. Print ~/message.txt, then wait. On HUP, print it again. On TERM, end with code 0.
trap 'cat ~/message.txt' HUP
trap 'exit 0' TERM
cat ~/message.txt
while true; do
  sleep 5 &
  wait $!
done
