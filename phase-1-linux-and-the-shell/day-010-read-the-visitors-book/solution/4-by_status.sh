# Print each status code and how many times it appears, like "200 14", sorted by code.
awk '{n[$9]++} END {for (s in n) print s, n[s]}' /var/log/duka/access.log | sort
