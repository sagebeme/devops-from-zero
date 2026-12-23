#!/usr/bin/env bash
# Three programs, two of them already running: one quiet, one greedy.
mkdir -p /srv/duka
printf '#!/bin/bash\nwhile true; do sleep 5; done\n' > /srv/duka/till-sync
printf '#!/bin/bash\nwhile true; do sleep 5; done\n' > /srv/duka/till-sync-old
printf '#!/bin/bash\nwhile true; do :; done\n' > /srv/duka/photo-resizer
printf '#!/bin/bash\necho counting\nsleep 20\n' > /srv/duka/count-stock
cat > /srv/duka/check-shelf <<'E'
#!/bin/bash
sleep 1
echo "shelf $1 ok" >> /tmp/shelves
E
chmod 755 /srv/duka/*
for p in till-sync till-sync-old photo-resizer; do nohup nice -n 10 /srv/duka/$p > /dev/null 2>&1 & done
sleep 0.5
