#!/usr/bin/env bash
# Kata: Every Kind. Print the kinds of record in dukaletu.example's zone file (first argument), each once, sorted.
named-checkzone -q -D dukaletu.example "$1" | awk '{print $4}' | sort -u
