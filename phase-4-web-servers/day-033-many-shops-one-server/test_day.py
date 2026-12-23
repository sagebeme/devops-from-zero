"""Day 33: Many Shops, One Server."""


def use(server, name):
    server.run(f"rm -f /etc/nginx/sites-enabled/*; install -m 644 /work/{name} /etc/nginx/sites-enabled/ "
               "&& nginx -t && systemctl restart nginx", user="root").check()


def get(server, host, path="/"):
    return server.run(f"curl -s -i -H 'Host: {host}' http://localhost{path}")


def test_each_name_gets_its_site(server):
    use(server, "sites.conf")
    for host in ("duka.test", "www.duka.test"):
        assert "<h1>Duka Letu</h1>" in get(server, host).out
    assert "Duka Letu's blog" in get(server, "blog.duka.test").out


def test_the_old_link_moves(server):
    use(server, "sites.conf")
    out = get(server, "duka.test", "/old-prices").out
    assert out.startswith("HTTP/1.1 301")
    assert "/products/" in out.lower().split("location:")[1].splitlines()[0]


def test_a_friendly_404(server):
    use(server, "sites.conf")
    out = get(server, "duka.test", "/nothing").out
    assert out.startswith("HTTP/1.1 404")
    assert "Pole!" in out


def test_other_names_get_nothing(server):
    use(server, "sites.conf")
    result = get(server, "someone-else.test")
    assert (result.out, result.code) == ("", 52)


def test_kata_pictures_dont_change(server):
    use(server, "kata.conf")
    assert "cache-control: max-age=2592000" in get(server, "duka.test", "/logo.png").out.lower()
    page = get(server, "duka.test").out
    assert page.startswith("HTTP/1.1 200")
    assert "cache-control" not in page.lower()
