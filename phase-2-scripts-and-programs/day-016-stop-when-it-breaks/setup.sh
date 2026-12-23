#!/usr/bin/env bash
# A live page, a good new page, a half-written one, and two archives.
h=/home/amina
echo '<html>old</html>' > $h/live.html
echo '<html>new</html>' > $h/new.html
echo '<html>half a pa' > $h/broken.html
mkdir -p $h/box/a && touch $h/box/one $h/box/two "$h/box/a/three 3"
tar -czf $h/good.tar.gz -C $h/box .
head -c 60 $h/good.tar.gz > $h/bad.tar.gz
rm -r $h/box
chown -R amina:amina $h
