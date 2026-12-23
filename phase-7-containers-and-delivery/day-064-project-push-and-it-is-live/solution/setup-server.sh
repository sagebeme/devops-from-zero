#!/usr/bin/env bash
# Make this server ready for "git push live main". Safe to run again.
set -euo pipefail
id duka > /dev/null 2>&1 || sudo useradd --system --no-create-home --shell /usr/sbin/nologin duka
id deploy > /dev/null 2>&1 || sudo useradd --create-home --shell /bin/bash deploy
sudo install -d -o deploy -g deploy -m 700 /home/deploy/.ssh
sudo install -o deploy -g deploy -m 600 ~/.ssh/authorized_keys /home/deploy/.ssh/authorized_keys

sudo install -d -o deploy -g deploy -m 755 /srv/git /srv/duka /srv/duka/releases
sudo -u deploy git init --quiet --bare --initial-branch=main /srv/git/shop.git
sudo install -o deploy -g deploy -m 755 /work/post-receive /srv/git/shop.git/hooks/post-receive

rule=$(mktemp)
echo 'deploy ALL=(root) NOPASSWD: /usr/bin/systemctl restart duka' > "$rule"
sudo visudo -cqf "$rule"
sudo install -m 440 "$rule" /etc/sudoers.d/deploy
rm "$rule"

sudo install -m 644 /work/duka.service /etc/systemd/system/duka.service
sudo systemctl daemon-reload
sudo systemctl enable --quiet duka
