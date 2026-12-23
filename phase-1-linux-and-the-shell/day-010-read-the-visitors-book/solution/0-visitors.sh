# Print each visitor's address in /var/log/duka/access.log once, sorted.
awk '{print $1}' /var/log/duka/access.log | sort -u
