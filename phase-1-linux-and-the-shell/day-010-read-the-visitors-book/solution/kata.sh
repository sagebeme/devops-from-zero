# Kata: Rush Hour. Print the busiest hour as two digits, like 09.
awk -F: '{print $2}' /var/log/duka/access.log | sort | uniq -c | sort -rn | awk 'NR == 1 {print $2}'
