#!/usr/bin/env bash
# Kata: The Lead Is Ill. Make this replica the main database: stop copying, forget the source, allow changes for good.
set -euo pipefail
sudo mysql <<'SQL'
STOP REPLICA;
RESET REPLICA ALL;
SET PERSIST super_read_only = OFF;
SET PERSIST read_only = OFF;
SQL
