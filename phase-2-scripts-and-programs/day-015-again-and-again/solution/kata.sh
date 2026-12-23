#!/usr/bin/env bash
# Kata: Dozens. Print the price of 1 to 12 of something that costs $1, like "3 x 60 = 180".
for (( i = 1; i <= 12; i++ )); do
  echo "$i x $1 = $((i * $1))"
done
