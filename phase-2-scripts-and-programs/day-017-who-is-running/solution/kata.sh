#!/usr/bin/env bash
# Kata: Head Count. Print how many processes each user has, like "root 5", most first, then by name.
ps -e -o user= | sort | uniq -c | sort -k1,1nr -k2 | awk '{print $2, $1}'
