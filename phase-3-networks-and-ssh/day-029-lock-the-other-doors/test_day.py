"""Day 29: Lock the Other Doors."""

import pytest


@pytest.fixture
def lab(fresh):
    return fresh


def knock(visitor, port):
    return visitor.run(f"nc -z -w 1 web-01 {port}").code == 0


def test_firewall(lab, target):
    web, visitor = lab["web-01"], lab["web-02"]
    assert knock(visitor, 8000)
    web.script("0-firewall.sh").check()
    assert "Status: active" in web.run("ufw status", user="root").out
    assert [knock(visitor, p) for p in (22, 80, 443, 8000)] == [True, True, True, False]
    web.run("nc -z -w 2 web-02 22").check()
    code = [ln for ln in (target / "0-firewall.sh").read_text().splitlines() if not ln.startswith("#")]
    first_ssh = next(i for i, ln in enumerate(code) if "allow" in ln and ("22" in ln or "ssh" in ln.lower()))
    enable = next(i for i, ln in enumerate(code) if "enable" in ln)
    assert first_ssh < enable, "allow SSH before you turn it on"


def test_only_from(lab):
    web = lab["web-01"]
    web.run("ufw allow 22/tcp && ufw --force enable", user="root").check()
    web.script("1-only_from.sh", lab["lb-01"].ip).check()
    assert knock(lab["lb-01"], 8000)
    assert not knock(lab["web-02"], 8000)


def test_close_it_and_slow_down(lab):
    web = lab["web-01"]
    web.run("ufw allow 22/tcp && ufw --force enable", user="root").check()
    assert knock(lab["web-02"], 9999)
    web.script("2-close_it.sh").check()
    assert not knock(lab["web-02"], 9999)
    web.script("3-slow_down.sh").check()
    assert "LIMIT" in web.run("ufw status", user="root").out
    assert [knock(lab["web-02"], 22) for _ in range(9)][-1] is False, "after many tries in a row, SSH should stop answering"


def test_kata_the_door_list(lab):
    web = lab["web-01"]
    web.run("ufw allow 22/tcp && ufw allow 80,443/tcp && ufw allow from 192.0.2.7 to any port 5000 proto tcp "
            "&& ufw deny 25/tcp && ufw --force enable", user="root").check()
    assert web.script("kata.sh").check().lines == ["22", "80", "443", "9999"]
