"""Day 19: Always On."""

import pytest


@pytest.fixture(scope="module")
def web(servers):
    server = servers["web-01"]
    server.script("install.sh").check()
    return server


def answers(server):
    return server.wait("curl -sf http://localhost:8000/ | grep -q 'Duka Letu'", 8)


def test_it_answers(web):
    assert answers(web), web.run("journalctl -u duka-site -n 5 --no-pager", user="root").out


def test_it_runs_as_duka(web):
    assert answers(web)
    assert web.run("ps -o user= -p $(systemctl show -p MainPID --value duka-site)").check().out.strip() == "duka"


def test_it_starts_at_boot(web):
    assert web.run("systemctl is-enabled duka-site").out == "enabled\n"


def test_installing_twice_is_fine(web):
    web.script("install.sh").check()
    assert web.run("systemctl is-active duka-site").out == "active\n"


def test_it_comes_back_after_a_crash(web):
    assert answers(web)
    old = web.run("systemctl show -p MainPID --value duka-site").out.strip()
    web.run(f"kill -KILL {old}", user="root").check()
    assert web.wait("sleep 1; systemctl is-active -q duka-site", 6)
    assert answers(web)
    assert web.run("systemctl show -p MainPID --value duka-site").out.strip() != old


def test_kata_a_small_change(web):
    web.run("install -D -m 644 /work/kata.conf /etc/systemd/system/duka-site.service.d/kata.conf && systemctl daemon-reload "
            "&& systemctl restart duka-site", user="root").check()
    pid = web.run("systemctl show -p MainPID --value duka-site").out.strip()
    assert "SHOP=Duka Letu" in web.run(f"tr '\\0' '\\n' < /proc/{pid}/environ", user="root").check().lines
    assert int(web.run("systemctl show -p MemoryMax --value duka-site").out) in (100 * 1024**2, 100 * 1000**2)
