#!/usr/bin/env bash
# The till: prints sales as results and bad ones as complaints.
mkdir -p /srv/duka
cat > /srv/duka/till <<'E'
#!/usr/bin/env bash
echo "sale 1 KES 160"
echo "sale 2 KES 60"
echo "till: sale 3 has no price" >&2
echo "sale 4 KES 150"
echo "till: drawer left open" >&2
E
chmod 755 /srv/duka/till
echo "Opened by Amina" > /home/amina/diary.txt
echo "yesterday" > /home/amina/takings.txt
echo "sale 0 KES 10" > /home/amina/history.txt
chown amina:amina /home/amina/*.txt
