# Kata: Which One Wins? Print the folder where the shell finds the command named by the first argument.
dirname "$(command -v "$1")"
