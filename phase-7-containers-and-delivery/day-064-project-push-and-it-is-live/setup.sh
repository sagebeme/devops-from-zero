#!/usr/bin/env bash
# dev-01: Wanjiru's repo, with the shop and its tests. web-01 starts empty.
[ "$(hostname)" = dev-01 ] || exit 0
git config --system user.name Wanjiru
git config --system user.email wanjiru@duka.test
git config --system init.defaultBranch main
printf 'Host *\n  StrictHostKeyChecking accept-new\n' > /etc/ssh/ssh_config.d/lab.conf
sudo -u amina bash <<'E'
mkdir ~/shop && cd ~/shop || exit
cp --no-preserve=mode /shop/duka.py .
cat > test_shop.py <<'T'
import os
import tempfile
import unittest

os.environ["DUKA_DATA"] = tempfile.mktemp()
import duka  # noqa: E402


class Shop(unittest.TestCase):
    def test_total(self):
        answer = duka.app.test_client().post("/api/orders", json={"product_id": 1, "quantity": 2})
        self.assertEqual(answer.json["total_kes"], 320)
T
git init -q && git add . && git commit -qm "The shop"
E
