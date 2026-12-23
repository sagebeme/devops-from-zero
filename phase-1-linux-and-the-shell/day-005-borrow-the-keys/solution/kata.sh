# Kata: Who Has a Real Shell? Print the names of the users whose shell is /bin/bash, one per line, sorted.
grep ':/bin/bash$' /etc/passwd | cut -d: -f1 | sort
