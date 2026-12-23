# Print how many answers were 500 or above. If there are none, print 0.
awk '$9 >= 500 {n++} END {print n + 0}' /var/log/duka/access.log
