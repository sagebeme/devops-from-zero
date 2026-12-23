#!/usr/bin/env bash
# The office folder, with the wrong permissions.
groupadd staff 2>/dev/null
useradd --create-home --shell /bin/bash otieno
usermod -aG staff amina
o=/home/amina/office
mkdir -p $o/drawer $o/archive/2025/march
printf '#!/usr/bin/env bash\necho "Duka Letu is open"\n' > $o/open_shop.sh
echo "Otieno 1200" > $o/wages.txt
echo "Saturday: Otieno" > $o/rota.txt
echo "cash count" > $o/drawer/cash.txt
echo "old" > $o/archive/list.txt
echo "older" > $o/archive/2025/march/list.txt
chown -R amina:staff $o
chmod 755 /home/amina $o
chmod 644 $o/open_shop.sh $o/wages.txt $o/rota.txt
chmod 777 $o/drawer
chmod -R 700 $o/archive
chmod 600 $o/archive/list.txt $o/archive/2025/march/list.txt
