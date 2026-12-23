"""Day 39: Are You Really Well?"""

from collections import Counter

import pytest

CURL = "curl -s --cacert /etc/haproxy/certs/duka.crt --resolve duka.test:443:127.0.0.1"


@pytest.fixture(scope="module")
def lb(servers):
    servers["lb-01"].script("install.sh").check()
    assert servers["lb-01"].wait(f"{CURL} -f https://duka.test/", 10)
    return servers["lb-01"]


def served(lb, times=6):
    ask = f"for i in $(seq {times}); do {CURL} -o /dev/null -w '%header{{x-served-by}}\\n' https://duka.test/; done"
    return Counter(lb.run(ask).out.split())


def test_https_at_the_door(lb):
    assert lb.run(f"{CURL} https://duka.test/").check().out == "scheme=https\n"
    out = lb.run("curl -si -H 'Host: duka.test' http://localhost/prices").out
    assert out.startswith("HTTP/1.1 301") and "https://duka.test/prices" in out
    assert lb.run("stat -c %a /etc/haproxy/certs/duka.pem", user="root").out == "600\n"


def test_a_sick_server_is_left_out_and_comes_back(lb, servers):
    assert set(served(lb)) == {"web-01", "web-02"}
    servers["web-02"].run("touch /srv/duka/sick", user="root").check()
    lb.run("sleep 8")
    assert served(lb) == {"web-01": 6}, "web-02 answers its port, but /readyz says 503"
    servers["web-02"].run("rm /srv/duka/sick", user="root").check()
    lb.run("sleep 6")
    assert set(served(lb)) == {"web-01", "web-02"}


def test_stats_are_private(lb, servers):
    assert "Statistics Report" in lb.run("curl -s http://127.0.0.1:8404/").out
    assert servers["web-01"].run("nc -z -w 1 lb-01 8404").code != 0


def test_kata_close_for_repairs(lb):
    lb.script("kata.sh", "web-01", "out").check()
    lb.run("sleep 0.5")
    assert served(lb) == {"web-02": 6}
    lb.script("kata.sh", "web-01", "in").check()
    lb.run("sleep 0.5")
    assert set(served(lb)) == {"web-01", "web-02"}
    assert lb.script("kata.sh", "web-01", "sideways").code == 2
