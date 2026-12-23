#!/usr/bin/env bash
# Print "ok" (exit 0) if both parts of replication run and it's less than 10 seconds behind, else "broken" (exit 1).
status=$(sudo mysql -e "SHOW REPLICA STATUS\G")
behind=$(awk '$1 == "Seconds_Behind_Source:" {print $2}' <<< "$status")
if grep -q "Replica_IO_Running: Yes" <<< "$status" && grep -q "Replica_SQL_Running: Yes" <<< "$status" &&
  [[ "$behind" =~ ^[0-9]$ ]]; then
  echo "ok"
else
  echo "broken"
  exit 1
fi
