#!/usr/bin/env bash
# Kata: Same Street? Print "same" if the two IPv4 addresses are on the same /24 network, "different" if not.
if [[ "${1%.*}" == "${2%.*}" ]]; then
  echo "same"
else
  echo "different"
fi
