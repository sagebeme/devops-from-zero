#!/usr/bin/env bash
# Put the new page ($1) live at $2. If it's missing or has no </html>, change nothing and fail.
# Copy it next door to the live page first, then swap it in with mv.
set -euo pipefail
new=$1
live=$2
grep -q '</html>' "$new"
cp "$new" "$live.next"
mv "$live.next" "$live"
