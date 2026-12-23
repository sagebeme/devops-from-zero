#!/usr/bin/env bash
# Two websites.
mkdir -p /srv/duka/products /srv/blog
echo "<h1>Duka Letu</h1>" > /srv/duka/index.html
echo "<h1>Products</h1>" > /srv/duka/products/index.html
echo "<h1>Pole! We can't find that page</h1>" > /srv/duka/404.html
echo "picture" > /srv/duka/logo.png
echo "<h1>Duka Letu's blog</h1>" > /srv/blog/index.html
