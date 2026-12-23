#!/usr/bin/env bash
# Run /srv/duka/check-shelf for a, b, c and d at the same time, wait for all four, then print "done".
for shelf in a b c d; do
  /srv/duka/check-shelf "$shelf" &
done
wait
echo "done"
