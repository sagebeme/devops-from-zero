# Print each page that answered 404, once, sorted.
awk '$9 == 404 {print $7}' /var/log/duka/access.log | sort -u
