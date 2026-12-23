#!/usr/bin/env bash
# A small access log. The addresses come from ranges reserved for examples.
mkdir -p /var/log/duka
line() { printf '%s - - [14/Mar/2026:%s +0300] "GET %s HTTP/1.1" %s %s "-" "Firefox"\n' "$@"; }
{
line 203.0.113.7 08:59:58 / 200 420000
line 203.0.113.7 09:15:02 /products 200 512000
line 198.51.100.4 09:15:40 /old-prices 404 153
line 198.51.100.4 09:16:01 /products 200 512000
line 192.0.2.88 09:40:12 /checkout 500 170
line 192.0.2.88 09:40:15 /checkout 502 170
line 203.0.113.7 10:02:33 /about 301 162
line 198.51.100.23 10:05:00 /old-prices 404 153
line 198.51.100.23 12:44:10 /favicon.ico 404 153
line 192.0.2.88 12:50:00 / 200 420000
} > /var/log/duka/access.log
