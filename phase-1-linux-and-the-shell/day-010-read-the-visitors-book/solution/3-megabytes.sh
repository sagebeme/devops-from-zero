# Print the total bytes sent, in megabytes, with one decimal place.
awk '{sum += $10} END {printf "%.1f\n", sum / 1000000}' /var/log/duka/access.log
