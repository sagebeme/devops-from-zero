#!/usr/bin/env bash
# Make /srv/duka/site on web-02 exactly like the one here.
rsync -a --delete /srv/duka/site/ web-02:/srv/duka/site/
