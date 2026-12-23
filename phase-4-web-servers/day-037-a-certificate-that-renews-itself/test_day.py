"""Day 37: A Certificate That Renews Itself."""

import pytest

LIVE = "/etc/letsencrypt/live/shop.duka.test"
SERVED = ("echo | openssl s_client -connect localhost:443 -servername shop.duka.test 2> /dev/null | openssl x509 -noout -serial")


@pytest.fixture(scope="module")
def web(servers):
    server = servers["web-01"]
    server.script("4-install.sh", timeout=120).check()
    return server


def test_a_certificate_from_the_ca(web):
    out = web.run(f"openssl x509 -in {LIVE}/cert.pem -noout -issuer -ext subjectAltName", user="root").check().out
    assert "Pebble" in out
    assert "DNS:shop.duka.test" in out


def test_the_site_uses_it(web):
    page = web.run("curl -s -k --resolve shop.duka.test:443:127.0.0.1 https://shop.duka.test/").check().out
    assert "trusted" in page
    assert web.run(SERVED).check().out == web.run(f"openssl x509 -in {LIVE}/cert.pem -noout -serial", user="root").out


def test_port_80_answers_the_ca_and_sends_people_on(web):
    web.run("mkdir -p /srv/duka/site/.well-known/acme-challenge && echo proof > /srv/duka/site/.well-known/acme-challenge/t", user="root")
    assert web.run("curl -s -H 'Host: shop.duka.test' http://localhost/.well-known/acme-challenge/t").out == "proof\n"
    out = web.run("curl -si -H 'Host: shop.duka.test' http://localhost/x").out
    assert out.startswith("HTTP/1.1 301") and "https://shop.duka.test/x" in out


def test_renewal_is_automatic(web):
    assert web.run("systemctl is-enabled certbot.timer").out == "enabled\n"
    assert web.run("systemctl is-active certbot.timer").out == "active\n"


def test_kata_and_the_hook(web):
    before = web.run(SERVED).check().out
    assert web.script("kata.sh", timeout=120).check().out == "renewed\n"
    assert web.wait(f'[ "$({SERVED})" != "{before.strip()}" ]', 8), "the disk has a new certificate but Nginx still serves the old one"
