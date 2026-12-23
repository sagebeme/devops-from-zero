#!/usr/bin/env bash
# A messy folder to tidy.
d=/home/amina/inbox
mkdir -p $d/paper/2025
echo "Unga 2kg 160" > $d/paper/prices.txt
echo "old" > $d/paper/2025/prices.txt
touch $d/logo.png $d/front-door.png "$d/shelf photo.png"
touch $d/draft.tmp $d/.hidden.tmp $d/tmp-prices.txt $d/notes.txt
chown -R amina:amina $d
