#!/usr/bin/env bash
# Kata: Delivery Fee. Arguments: distance in km, order total. Print the fee, or "too far" (the README has the rules).
km=$1
total=$2
if (( km > 10 )); then
  echo "too far"
elif (( total >= 3000 )); then
  echo 0
elif (( km <= 5 )); then
  echo 100
else
  echo 200
fi
