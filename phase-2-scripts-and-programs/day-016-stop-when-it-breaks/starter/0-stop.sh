#!/usr/bin/env bash
# Empties the folder named by the first argument. Make it stop when anything fails.
cd "$1"
rm -rf ./*
echo "Emptied $1"
