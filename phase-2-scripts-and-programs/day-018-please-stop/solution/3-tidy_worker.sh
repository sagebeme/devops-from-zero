#!/usr/bin/env bash
# Write your PID to ~/worker.pid, then add a line to ~/worker.log twice a second.
# On TERM: remove the PID file, add "bye" to the log, and end with code 0.
trap 'rm -f ~/worker.pid; echo "bye" >> ~/worker.log; exit 0' TERM
echo $$ > ~/worker.pid
while true; do
  echo "working" >> ~/worker.log
  sleep 0.5 &
  wait $!
done
