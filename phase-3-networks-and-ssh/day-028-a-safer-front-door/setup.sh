#!/usr/bin/env bash
# The site on both servers (the second is out of date), a page only web-02 itself can see, and no questions about new hosts.
mkdir -p /srv/duka/site/photos
echo "<h1>Duka Letu</h1>" > /srv/duka/site/index.html
printf 'Host *\n  StrictHostKeyChecking accept-new\n' > /etc/ssh/ssh_config.d/practice.conf
if [ "$(hostname)" = web-01 ]; then
  echo "<h1>Duka Letu: new prices!</h1>" > /srv/duka/site/index.html
  echo "picture" > "/srv/duka/site/photos/front door.txt"
else
  echo "old offer" > /srv/duka/site/january-offer.html
  mkdir /srv/stock && echo "sugar: 12 bags" > /srv/stock/index.html
  systemd-run -q --unit stock python3 -m http.server 8000 --bind 127.0.0.1 --directory /srv/stock
fi
chown -R amina:amina /srv/duka
