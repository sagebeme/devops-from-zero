#!/usr/bin/env bash
# Makes a week of visits. The same "random" numbers every time, so everyone gets the same answers.
mkdir -p /var/log/duka
awk 'function r(n) { seed = (seed * 1103 + 12345) % 65536; return int(seed / 65536 * n) }
BEGIN {
  seed = 7
  split("/ / / / /products /products /products?page=2 /about /contact /old-prices /checkout", page, " ")
  split("Firefox Chrome Safari Googlebot/2.1", agent, " ")
  for (i = 0; i < 1200; i++) {
    p = page[1 + r(11)]; status = 200; size = 900 + r(40000)
    if (p == "/old-prices") status = 404
    if (p == "/checkout" && r(10) == 0) status = 500
    hour = 6 + r(8) + r(9)
    printf "192.0.2.%d - - [%02d/Mar/2026:%02d:%02d:%02d +0300] \"GET %s HTTP/1.1\" %d %d \"-\" \"%s\"\n",
      1 + r(24), 9 + int(i / 172), hour, r(60), r(60), p, status, size, agent[1 + r(4)]
  }
}' > /var/log/duka/access.log
