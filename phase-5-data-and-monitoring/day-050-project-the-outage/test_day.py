"""Day 50: Project: The Outage. The tests run in this order: the outage, the repair, and what comes after."""

import re

import pytest


@pytest.fixture(scope="module")
def outage(servers):
    """check-shop.sh's answer while the shop is still broken."""
    lb = servers["lb-01"]
    assert lb.wait("curl -s http://web-01:8000/healthz && curl -s http://web-02:8000/healthz", 20)
    assert lb.run("curl -s -o /dev/null -w '%{http_code}' http://localhost/").out == "503"
    return lb.script("check-shop.sh")


@pytest.fixture(scope="module")
def shop(servers, outage):
    for _ in range(2):
        servers["db-01"].script("fix.sh", timeout=90).check()
    return servers


def test_the_check_points_at_the_database(outage):
    assert (outage.lines, outage.code) == (["door broken", "shops ok", "database broken"], 1)


def test_the_shop_is_open_again(shop):
    lb = shop["lb-01"]
    assert lb.wait("curl -s http://localhost/ | grep -q 'Unga 2kg'", 20)
    order = lb.run("""curl -s --json '{"product_id": 1, "quantity": 1}' http://localhost/api/orders""").out
    assert '"total_kes":160' in order
    assert lb.script("check-shop.sh").check().lines == ["door ok", "shops ok", "database ok"]


def test_only_the_web_servers_reach_mysql(shop):
    assert shop["web-01"].run("nc -z -w 2 db-01 3306").code == 0
    assert shop["web-02"].run("nc -z -w 2 db-01 3306").code == 0
    assert shop["lb-01"].run("nc -z -w 2 db-01 3306").code != 0


def test_the_check_sees_one_dead_web_server(shop):
    lb = shop["lb-01"]
    shop["web-02"].run("systemctl stop duka", user="root").check()
    lb.run("sleep 4")  # long enough for HAProxy to notice and stop sending visitors there
    result = lb.script("check-shop.sh")
    shop["web-02"].run("systemctl start duka", user="root").check()
    assert (result.lines, result.code) == (["door ok", "shops broken", "database ok"], 1)


def test_the_postmortem(target):
    text = (target / "POSTMORTEM.md").read_text()
    parts = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", text, re.M | re.S))
    for name in ("Summary", "Impact", "Timeline", "Root cause", "What went well", "What went badly", "Actions"):
        assert parts.get(name, "").strip(), f"the part '{name}' is missing"
    assert "TODO" not in text
    assert len(re.findall(r"^- \d\d:\d\d ", parts["Timeline"], re.M)) >= 4
    assert len(re.findall(r"^- \[[ x]\] .+\(owner: .+, by: \d{4}-\d\d-\d\d\)$", parts["Actions"], re.M)) >= 2
    assert not re.search("Otieno|Wanjiru|Amina|careless|stupid|fault of", text), "blameless: no names"


def test_kata_rewrite_the_blame(target):
    answers = [ln.rsplit("=", 1)[1].strip() for ln in (target / "kata.txt").read_text().splitlines() if "=" in ln]
    assert answers == ["no", "yes", "no", "yes", "no", "yes"]
