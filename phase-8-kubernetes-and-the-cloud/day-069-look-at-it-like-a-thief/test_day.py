"""Day 69: Look at It Like a Thief. The tests run in this order: the audit, the repair, and what comes after."""

import re

import pytest

PROBLEMS = ["ssh-password", "ssh-root", "firewall-off", "port 9000", "login support", "sudo support",
            "secret /etc/duka/duka.env", "secret /srv/old/backup.conf"]


@pytest.fixture(scope="module")
def before(servers):
    return servers["web-01"].script("audit.sh", user="root")


@pytest.fixture(scope="module")
def web(servers, before):
    for _ in range(2):
        servers["web-01"].script("harden.sh").check()
    return servers["web-01"]


def test_the_audit_finds_everything(before):
    assert (before.lines, before.code) == (PROBLEMS, 1)


def test_nothing_is_left(before, web):
    assert before.lines, "audit.sh has to find something first"
    after = web.script("audit.sh", user="root")
    assert (after.out, after.code) == ("", 0)


def test_the_shop_is_open_and_amina_gets_in(servers, web):
    office = servers["office-01"]
    assert "Duka Mpya" in office.run("curl -s -m 3 http://web-01/").out
    office.run("ssh -o StrictHostKeyChecking=accept-new web-01 true").check()
    assert office.run("nc -z -w 1 web-01 9000").code != 0
    assert "publickey" in office.run("ssh -o PubkeyAuthentication=no -o BatchMode=yes kamau@web-01 true").err
    assert "password" not in office.run("ssh -v -o PubkeyAuthentication=no -o BatchMode=yes kamau@web-01 true 2>&1 | grep continue").out
    assert web.run("systemctl is-enabled duka; id kamau").code == 0


def test_the_audit_sees_a_problem_that_comes_back(web):
    web.run("systemd-run -q --unit again python3 -m http.server 8888", user="root").check()
    assert web.wait("nc -z localhost 8888", 5)
    assert web.script("audit.sh", user="root").lines == ["port 8888"]
    web.run("systemctl stop again", user="root")


def test_the_review(target):
    text = (target / "REVIEW.md").read_text()
    rows = re.findall(r"^\|[^|]+\|\s*([1-3])\s*\|\s*([1-3])\s*\|\s*(\d)\s*\|\s*\S[^|]+\|$", text, re.M)
    products = [int(p) for *_, p in rows]
    assert len(rows) >= 3 and "TODO" not in text
    assert all(int(a) * int(b) == int(p) for a, b, p in rows) and products == sorted(products, reverse=True)


def test_kata_paying_for_nothing(box):
    result = box.script("kata.sh", "/work/usage.csv").check()
    assert result.lines == ["old-test", "disk-old-demo", "address-2", "backup-2025", "saves 9670 a month"]
    box.run("printf 'name,kind,cpu,attached,age,kes\\nx,server,5,,1,10\\ny,backup,,,90,10\\n' > u").check()
    assert box.script("kata.sh", "u").lines == ["saves 0 a month"]
