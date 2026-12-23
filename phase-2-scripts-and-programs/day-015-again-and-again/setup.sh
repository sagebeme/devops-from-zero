#!/usr/bin/env bash
# Photos with the wrong ending, and a stock list whose last line has no line ending.
h=/home/amina
mkdir -p $h/photos
touch $h/photos/shop.jpeg "$h/photos/front door.jpeg" $h/photos/logo.png $h/photos/jpeg-notes.txt
printf 'sugar,12,150\nmilk 500ml,40,60\nsoap,7,45' > $h/stock.csv
chown -R amina:amina $h
