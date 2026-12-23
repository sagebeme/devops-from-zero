"""Day 36: The Padlock."""

import pytest


@pytest.fixture(scope="module")
def certs(servers):
    server = servers["web-01"]
    server.script("make-cert.sh", "/home/amina/tls").check()
    server.run("test -s tls/duka.crt -a -s tls/ca.crt").check()
    return server


@pytest.fixture(scope="module")
def site(certs):
    certs.run("install -D -m 600 -t /etc/nginx/tls /home/amina/tls/duka.key /home/amina/tls/duka.crt && "
              "install -m 644 /work/duka.conf /etc/nginx/sites-enabled/ && nginx -t && systemctl restart nginx", user="root").check()
    return certs


CURL = "curl -s -i --cacert tls/ca.crt --resolve duka.test:443:127.0.0.1 --resolve www.duka.test:443:127.0.0.1"


def test_certificate(certs):
    certs.run("openssl verify -CAfile tls/ca.crt tls/duka.crt").check()
    names = certs.run("openssl x509 -in tls/duka.crt -noout -ext subjectAltName").check().out
    assert "DNS:duka.test" in names and "DNS:www.duka.test" in names
    assert certs.run("stat -c %a tls/ca.key tls/duka.key").lines == ["600", "600"]
    certs.run(f"openssl x509 -in tls/duka.crt -noout -checkend {59 * 86400}").check()
    assert certs.run(f"openssl x509 -in tls/duka.crt -noout -checkend {61 * 86400}").code == 1


def test_the_padlock(site):
    for name in ("duka.test", "www.duka.test"):
        out = site.run(f"{CURL} https://{name}/").check().out
        assert "Duka Letu, safely" in out
        assert "strict-transport-security: max-age=" in out.lower()
    assert site.run("curl -s https://localhost/").code != 0, "a stranger's machine shouldn't trust this practice CA"


def test_plain_visitors_are_sent_to_https(site):
    out = site.run("curl -s -i -H 'Host: duka.test' 'http://localhost/prices.html?x=1'").check().out
    assert out.startswith("HTTP/1.1 301")
    assert "https://duka.test/prices.html?x=1" in out


def test_kata_how_long_have_we_got(certs):
    make = "openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout k -out c{0} -days {0} -subj /CN=x"
    certs.run(f"{make.format(30)}; {make.format(5)}").check()
    long, short = certs.script("kata.sh", "c30"), certs.script("kata.sh", "c5")
    assert long.out.strip() in ("29", "30") and long.code == 0
    assert short.out.strip() in ("4", "5") and short.code == 1
