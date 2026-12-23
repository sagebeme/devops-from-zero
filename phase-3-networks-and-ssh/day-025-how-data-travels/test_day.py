"""Day 25: How Data Travels."""

import re
import time


def test_by_hand(server, target):
    out = server.script("0-by_hand.sh").check().out
    assert out.startswith("HTTP/1.0 200 OK")
    assert "Unga 2kg: KES 160" in out
    assert not re.search(r"^[^#]*curl", (target / "0-by_hand.sh").read_text(), re.M), "by hand, with nc"


def test_leaflet(server, servers):
    start = time.monotonic()
    server.script("1-leaflet.sh", "sugar is low").check()
    assert time.monotonic() - start < 3
    assert "sugar is low" in servers["web-02"].run("cat /tmp/leaflets").out


def test_open_calls(server):
    assert server.script("2-open_calls.sh").check().out.strip() == "0"
    server.run("for i in 1 2 3; do (sleep 8 | nc web-02 8000 > /dev/null 2>&1 &) ; done").check()
    time.sleep(0.5)
    assert server.script("2-open_calls.sh").check().out.strip() == "3"


def test_layers(target):
    answers = [ln.split("=", 1)[1].strip() for ln in (target / "3-layers.txt").read_text().splitlines() if "=" in ln]
    assert answers == ["application", "transport", "internet", "link", "transport", "application"]


def test_kata_where_did_the_time_go(server):
    fast = re.fullmatch(r"connect (\d+) wait (\d+)\n", server.script("kata.sh", "http://web-02:8000/").check().out)
    slow = re.fullmatch(r"connect (\d+) wait (\d+)\n", server.script("kata.sh", "http://web-02:8000/slow").check().out)
    assert fast and slow
    assert int(fast[2]) < 400 < int(slow[2]) + 1
    assert int(slow[1]) < 400
