#!/usr/bin/env bash
# A helper command in ~/bin, and a file whose name has spaces.
mkdir -p /home/amina/bin /home/amina/copies
printf '#!/usr/bin/env bash\necho "Duka helper"\n' > /home/amina/bin/duka-help
chmod 755 /home/amina/bin/duka-help
echo "bread, milk" > "/home/amina/my shopping list.txt"
chown -R amina:amina /home/amina
