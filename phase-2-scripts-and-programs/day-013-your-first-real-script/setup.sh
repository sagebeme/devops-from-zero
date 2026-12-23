#!/usr/bin/env bash
# A script saved on Windows, a stock list, and a health check that works.
h=/home/amina
printf '#!/usr/bin/env bash\r\necho "Duka Letu is open"\r\n' > $h/open.sh
chmod 755 $h/open.sh
printf 'milk powder\nsugar\nsoap (blue)\n' > $h/stock.txt
mkdir -p /srv/duka
printf '#!/usr/bin/env bash\nexit 0\n' > /srv/duka/health
chmod 755 /srv/duka/health
chown amina:amina $h/*
