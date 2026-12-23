# Print the name of the package that owns the file given as the first argument, and nothing else.
dpkg -S "$1" | cut -d: -f1
