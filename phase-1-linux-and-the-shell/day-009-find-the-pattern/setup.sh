#!/usr/bin/env bash
# Phone numbers, messages and a settings file. All the numbers are made up.
h=/home/amina
printf '%s\n' 0712345678 +254712345678 0112345678 07123 'call me' 90712345678 0812345678 '0722000111 (shop)' > $h/phones.txt
printf '%s\n' 'Where is order DL-10442 please' 'DL-10450 and DL-10451 are late' 'My code is DL-77' 'Asante!' > $h/messages.txt
cat > $h/shop.conf <<'E'
# Duka Letu settings
name = Duka Letu
report = daily

port = 80
# port = 9999 was the old test port
E
chown amina:amina $h/*
