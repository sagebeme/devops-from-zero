#!/usr/bin/env bash
# End with 0 if ~/stock.txt has a line that is exactly the first argument, 1 if not. Print nothing.
grep -qxF -- "$1" ~/stock.txt
