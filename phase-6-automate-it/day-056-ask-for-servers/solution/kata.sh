#!/usr/bin/env bash
# Kata: In Step? Compare reality with the OpenTofu code in the folder $1: "in step" (0), "drift" (1) or "error" (2).
tofu -chdir="$1" plan -detailed-exitcode -input=false > /dev/null 2>&1
case $? in
  0) echo "in step" ;;
  2) echo "drift"; exit 1 ;;
  *) echo "error"; exit 2 ;;
esac
