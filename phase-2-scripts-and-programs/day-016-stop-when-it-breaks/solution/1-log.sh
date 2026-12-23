#!/usr/bin/env bash
# Functions for other scripts.
# log WORDS...  prints "[INFO] WORDS" on standard error.
# die WORDS...  prints "[ERROR] WORDS" on standard error and ends the script with code 1.
log() {
  echo "[INFO] $*" >&2
}

die() {
  echo "[ERROR] $*" >&2
  exit 1
}
