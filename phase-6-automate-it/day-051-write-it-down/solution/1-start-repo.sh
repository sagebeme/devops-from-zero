#!/usr/bin/env bash
# Start a Git repo in the folder $1 with this server's Nginx site in it. If there's a repo already, change nothing.
set -euo pipefail
repo=${1:?Usage: start-repo.sh FOLDER}
[ -d "$repo/.git" ] && exit 0
site=/etc/nginx/sites-available/duka
install -D -m 644 "$site" "$repo/files$site"
printf '*.env\n*.key\n' > "$repo/.gitignore"
cd "$repo"
git init --quiet
git add .gitignore files
git commit --quiet -m "Start: the settings as they are on the server today"
