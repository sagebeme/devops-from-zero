# Kata: Is It Installed? Print yes if the package named by the first argument is installed, no if it isn't.
dpkg-query -W -f='${Status}' "$1" 2> /dev/null | grep -q '^install ok installed$' && echo yes || echo no
