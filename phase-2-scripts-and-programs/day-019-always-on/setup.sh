#!/usr/bin/env bash
# The website's files, and a user with no login for the program to run as.
mkdir -p /srv/duka/site
echo '<h1>Duka Letu</h1>' > /srv/duka/site/index.html
useradd --system --no-create-home --shell /usr/sbin/nologin duka
