#!/usr/bin/env bash
# Runs on lb-01. Prints "door", "shops" and "database", each ok or broken. Ends with 1 if any is broken.
code=0

# good URL: true if it answers with a 200 within 5 seconds.
good() { [ "$(curl -s -m 5 -o /dev/null -w '%{http_code}' "$1")" = 200 ]; }

# report NAME STATUS: print the line, and remember a failure.
report() {
  if [ "$2" -eq 0 ]; then echo "$1 ok"; else echo "$1 broken"; code=1; fi
}

good http://localhost/
report door $?
good http://web-01:8000/healthz && good http://web-02:8000/healthz
report shops $?
good http://web-01:8000/readyz || good http://web-02:8000/readyz
report database $?
exit "$code"
