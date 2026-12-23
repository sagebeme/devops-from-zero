#!/usr/bin/env bash
# Every check, in one place: the robot runs this, and so do you.
set -euo pipefail
ruff check .
python -m pytest -q
