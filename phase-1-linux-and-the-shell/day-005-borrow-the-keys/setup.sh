#!/usr/bin/env bash
# The website's files, still owned by root, and a group for people who work the till.
groupadd cashiers
mkdir -p /srv/duka/site/photos
echo "<h1>Duka Letu</h1>" > /srv/duka/site/index.html
echo "picture" > /srv/duka/site/photos/shop.txt
