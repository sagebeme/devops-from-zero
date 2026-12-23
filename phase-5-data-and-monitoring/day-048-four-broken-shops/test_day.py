"""Day 48: Four Broken Shops."""

import pytest

TOWNS = ["kisumu", "nakuru", "eldoret", "thika"]


@pytest.fixture(scope="module")
def repaired(servers):
    for town in TOWNS:
        servers[town].script(f"{town}.sh").check()
    return servers


@pytest.mark.parametrize("town", TOWNS)
def test_a_visitor_from_outside_sees_the_shop(repaired, town):
    visitor = repaired[TOWNS[TOWNS.index(town) - 1]]
    assert visitor.wait(f"curl -s -m 2 http://{town}/ | grep -q 'Unga 2kg'", 10), visitor.run(f"curl -i -m 2 http://{town}/").out


@pytest.mark.parametrize("town", TOWNS)
def test_it_survives_a_restart(repaired, town):
    server = repaired[town]
    enabled = server.run("systemctl list-unit-files --state=enabled --no-legend | awk '{print $1}'", user="root").lines
    assert {"nginx.service", "duka.service"} <= set(enabled)
    assert "old-site.service" not in enabled
    server.run("systemctl restart duka nginx", user="root").check()
    visitor = repaired[TOWNS[TOWNS.index(town) - 1]]
    assert visitor.wait(f"curl -s -m 2 http://{town}/ | grep -q 'Unga 2kg'", 10)
    assert server.run("ps -o user= -C gunicorn | sort -u").out.split() == ["duka"], "the shop must not run as root"


@pytest.mark.passes_on_starter
def test_the_firewall_is_still_on(repaired):
    rules = repaired["eldoret"].run("ufw status", user="root").out
    assert "Status: active" in rules and "22/tcp" in rules
    assert repaired["thika"].run("nc -z -w 1 eldoret 8000").code != 0


def test_causes(target):
    answers = dict(ln.split("=", 1) for ln in (target / "causes.txt").read_text().split())
    assert answers == {"kisumu": "port", "nakuru": "permission", "eldoret": "firewall", "thika": "address"}


def test_kata_which_step(box):
    broken = """import http.server
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(int(self.server.server_port) - 8000)
        self.end_headers()
import sys
http.server.HTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()"""
    box.run("cat > s.py; for p in 8200 8404 8503; do setsid python3 s.py $p > /dev/null 2>&1 & done", stdin=broken).check()
    assert box.wait("nc -z localhost 8200 && nc -z localhost 8404 && nc -z localhost 8503", 10)
    for host, port, word in (("localhost", 8200, "ok"), ("localhost", 8404, "ok"), ("localhost", 8503, "http"),
                             ("localhost", 8999, "port"), ("nowhere.invalid", 80, "name")):
        result = box.script("kata.sh", host, str(port))
        assert (result.out, result.code == 0) == (word + "\n", word == "ok")
