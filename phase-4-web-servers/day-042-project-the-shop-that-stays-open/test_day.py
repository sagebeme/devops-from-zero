"""Day 42: Project: The Shop That Stays Open."""

import re

import pytest


@pytest.fixture(scope="module")
def shop(servers):
    lb = servers["lb-01"]
    for name in ("web-01", "web-02"):
        servers[name].script("setup-web.sh", lb.ip, timeout=90).check()
    lb.script("setup-lb.sh", timeout=90).check()
    assert lb.wait("curl -skf -H 'Host: duka.test' https://localhost/", 15)
    lb.run("sleep 3")
    return servers


def check(shop):
    result = shop["lb-01"].script("check.sh", timeout=120)
    return dict(ln.split(": ") for ln in result.lines), result.code


def test_both_servers_share_the_work(shop):
    counts, code = check(shop)
    assert counts == {"web-01": "10", "web-02": "10", "failed": "0"}
    assert code == 0


def test_the_padlock_and_the_version(shop):
    lb = shop["lb-01"]
    page = lb.run("curl -s --cacert /etc/haproxy/certs/duka.crt --resolve duka.test:443:127.0.0.1 https://duka.test/").check().out
    assert "Version 1.0" in page
    assert lb.run("curl -si -H 'Host: duka.test' http://localhost/").out.startswith("HTTP/1.1 301")
    assert lb.run("curl -sk -o /dev/null -w '%{http_code}' https://localhost/metrics").out == "403"


def test_only_the_load_balancer_gets_in(shop):
    assert shop["lb-01"].run("nc -z -w 2 web-01 80").code == 0
    for port in ("80", "8000"):
        assert shop["web-01"].run(f"nc -z -w 1 web-02 {port}").code != 0, f"web-02's port {port} should be closed to web-01"
    for port, is_open in (("443", True), ("22", True), ("8404", False)):
        assert (shop["web-01"].run(f"nc -z -w 1 lb-01 {port}").code == 0) is is_open


def test_setup_is_safe_to_run_twice(shop):
    shop["web-01"].script("setup-web.sh", shop["lb-01"].ip, timeout=90).check()
    shop["lb-01"].script("setup-lb.sh", timeout=90).check()
    shop["lb-01"].run("sleep 4")
    assert check(shop)[1] == 0


def test_a_dead_server_goes_unnoticed(shop):
    shop["web-02"].run("systemctl stop duka", user="root").check()
    shop["lb-01"].run("sleep 4")
    assert check(shop) == ({"web-01": "20", "web-02": "0", "failed": "0"}, 0)
    shop["web-02"].run("systemctl start duka", user="root").check()
    shop["lb-01"].run("sleep 5")
    assert check(shop)[0]["web-02"] == "10"


def test_kata_one_page_for_the_next_person(target):
    text = (target / "RUNBOOK.md").read_text()
    for heading in ("What runs where", "Is it healthy?", "A web server is down", "Undo"):
        section = re.search(rf"^## {re.escape(heading)}$(.*?)(?=^## |\Z)", text, re.M | re.S)
        assert section, f"no '## {heading}'"
        assert "```" in section[1], f"'{heading}' has no command"
