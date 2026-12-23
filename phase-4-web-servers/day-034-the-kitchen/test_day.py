"""Day 34: The Kitchen."""

import pytest

READY = "curl -sf http://127.0.0.1:8000/readyz"


@pytest.fixture(scope="module")
def web(servers):
    server = servers["web-01"]
    server.script("install.sh").check()
    assert server.wait(READY, 15), server.run("journalctl -u duka -n 15 --no-pager", user="root").out
    return server


def test_the_shop_works(web):
    page = web.run("curl -s http://127.0.0.1:8000/").check().out
    assert "<h1>Duka Letu</h1>" in page and "Version 1.0" in page
    order = web.run("""curl -s --json '{"product_id": 2, "quantity": 2}' http://127.0.0.1:8000/api/orders""").check().out
    assert '"total_kes":300' in order


def test_it_runs_safely(web):
    pid = web.run("systemctl show -p MainPID --value duka").out.strip()
    assert web.run(f"ps -o user= -p {pid}").out.strip() == "duka"
    assert "gunicorn" in web.run(f"ps -o cmd= -p {pid}").out
    assert web.run("ss -tlnH 'sport = :8000'").out.split()[3] == "127.0.0.1:8000", "visitors come through Nginx, not here"
    assert web.run("stat -c '%a %U' /etc/duka/duka.env", user="root").out == "600 root\n"
    assert web.run("ls /var/lib/duka", user="root").lines == ["duka.db"]


def test_it_comes_back_and_starts_at_boot(web):
    assert web.run("systemctl is-enabled duka").out == "enabled\n"
    web.run("kill -KILL $(systemctl show -p MainPID --value duka)", user="root").check()
    assert web.wait(f"sleep 1; {READY}", 15)


def test_reload_and_install_again(web):
    pid = web.run("systemctl show -p MainPID --value duka").out
    web.run("systemctl reload duka", user="root").check()
    assert web.wait(READY, 10)
    assert web.run("systemctl show -p MainPID --value duka").out == pid
    web.script("install.sh").check()
    assert web.wait(READY, 10)


def test_kata_a_smaller_cage(web):
    web.run("install -D -m 644 /work/kata.conf /etc/systemd/system/duka.service.d/cage.conf && systemctl daemon-reload "
            "&& systemctl restart duka", user="root").check()
    assert web.wait(READY, 15)
    shown = web.run("systemctl show duka -p NoNewPrivileges -p ProtectSystem -p ProtectHome -p PrivateTmp").out
    for want in ("NoNewPrivileges=yes", "ProtectSystem=strict", "ProtectHome=yes", "PrivateTmp=yes"):
        assert want in shown
    web.run("""curl -sf --json '{"product_id": 1, "quantity": 1}' http://127.0.0.1:8000/api/orders""").check()
