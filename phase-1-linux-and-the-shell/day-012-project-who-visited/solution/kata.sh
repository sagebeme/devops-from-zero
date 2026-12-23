# Kata: Robots at the Door. Print the share of requests in the log (first argument) from robots, like 12%
awk 'tolower($0) ~ /bot/ {n++} END {printf "%.0f%%\n", 100 * n / NR}' "$1"
