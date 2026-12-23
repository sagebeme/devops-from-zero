# Print ~/shop.conf without its empty lines and without lines that start with #
grep -vE '^(#|$)' ~/shop.conf
