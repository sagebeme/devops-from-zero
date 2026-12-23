"""Day 38: Two Servers, One Door."""

from collections import Counter

import pytest


@pytest.fixture(scope="module")
def lb(servers):
    servers["lb-01"].script("install.sh").check()
    return servers["lb-01"]


def served(server, times):
    ask = f"for i in $(seq {times}); do curl -sI http://localhost/ | tr -d '\\r' | awk 'tolower($1) == \"x-served-by:\" {{print $2}}'; done"
    return Counter(server.run(ask).out.split())


def test_both_servers_take_turns(lb):
    assert lb.wait("curl -sf http://localhost/ > /dev/null", 8)
    assert served(lb, 10) == {"web-01": 5, "web-02": 5}


def test_settings_are_clean_and_survive_a_restart(lb):
    result = lb.run("haproxy -c -f /etc/haproxy/haproxy.cfg", user="root").check()
    assert "WARNING" not in result.out + result.err
    assert lb.run("systemctl is-enabled haproxy").out == "enabled\n"


def test_a_stopped_server_is_left_out(lb, servers):
    servers["web-02"].run("systemctl stop duka", user="root").check()
    lb.run("sleep 7")
    assert served(lb, 6) == {"web-01": 6}


def test_kata_the_bigger_sister(fresh):
    lb = fresh["lb-01"]
    lb.run("install -m 644 /work/kata.cfg /etc/haproxy/haproxy.cfg && systemctl restart haproxy", user="root").check()
    assert lb.wait("curl -sf http://localhost/ > /dev/null", 8)
    assert served(lb, 12) == {"web-01": 8, "web-02": 4}
