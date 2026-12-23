"""Day 32: Open for Business."""

import pytest


@pytest.fixture(scope="module")
def web(servers):
    servers["web-01"].script("install.sh").check()
    return servers["web-01"]


def get(server, path, extra=""):
    return server.run(f"curl -s -i {extra} -H 'Host: duka.test' http://localhost{path}").check().out


def test_the_pages(web):
    assert "Open 7am to 9pm" in get(web, "/")
    assert "a picture of the shop" in get(web, "/photos/shop.txt")
    assert get(web, "/nothing").startswith("HTTP/1.1 404")


def test_on_at_boot_and_installs_twice(web):
    assert web.run("systemctl is-enabled nginx").out == "enabled\n"
    web.script("install.sh").check()
    assert web.run("readlink /etc/nginx/sites-enabled/duka").out == "/etc/nginx/sites-available/duka\n"


def test_kata_who_answered(web):
    web.run("install -m 644 /work/kata.conf /etc/nginx/sites-available/duka && nginx -t && systemctl reload nginx", user="root").check()
    assert web.wait("curl -sI -H 'Host: duka.test' http://localhost/ | grep -qi 'X-Served-By: web-01'", 5)
    assert "x-served-by: web-01" in get(web, "/nothing").lower(), "404s need it too: always"
    assert "Open 7am" in get(web, "/")
