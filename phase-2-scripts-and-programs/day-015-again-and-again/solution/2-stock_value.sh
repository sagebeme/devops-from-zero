#!/usr/bin/env bash
# ~/stock.csv has lines like sugar,12,150 (name, how many, price each). Print "NAME: VALUE" for each, then "Total: SUM".
total=0
while IFS=, read -r name count price || [[ -n "$name" ]]; do
  value=$((count * price))
  echo "$name: $value"
  total=$((total + value))
done < ~/stock.csv
echo "Total: $total"
