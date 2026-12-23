# Kata: Say It in Numbers. Print the permissions of the file named by the first argument, as numbers only.
stat -c %a "$1"
