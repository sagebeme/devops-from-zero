"""Day 31: Project: Follow the Request."""


def trace(server, url):
    result = server.script("trace.sh", url)
    return result.lines, result.code


def test_the_good_case(server, servers):
    lines, code = trace(server, "http://shop.duka.test:8000/")
    assert lines == ["Name: shop.duka.test", f"Address: {servers['web-02'].ip}", "Port: 8000", "Connects: yes", "Status: 200",
                     "Served by: web-02", "Verdict: ok"]
    assert code == 0


def test_port_80_is_the_default(server):
    lines, code = trace(server, "http://web-02")
    assert "Port: 80" in lines
    assert (lines[-1], code) == ("Verdict: ok", 0)


def test_not_a_url(server):
    result = server.script("trace.sh", "shop please")
    assert (result.out, result.code) == ("", 2)
    assert result.err.strip()


def test_unknown_name(server):
    lines, code = trace(server, "http://no-such-shop.test/")
    assert lines == ["Name: no-such-shop.test", "Address: not found", "Verdict: name problem"]
    assert code == 3


def test_closed_door(server):
    lines, code = trace(server, "http://shop.duka.test:81/")
    assert lines[-2:] == ["Connects: no", "Verdict: connection problem"]
    assert code == 4


def test_broken_and_missing_pages(server):
    lines, code = trace(server, "http://shop.duka.test:8000/broken")
    assert (lines[-3], lines[-1], code) == ("Status: 503", "Verdict: server problem", 5)
    lines, code = trace(server, "http://shop.duka.test:8000/nothing")
    assert (lines[-3], lines[-1], code) == ("Status: 404", "Verdict: wrong address or no permission", 6)


def test_no_served_by_header(server):
    lines, _ = trace(server, "http://shop.duka.test:8000/plain")
    assert "Served by: unknown" in lines


def test_kata_put_it_in_order(target):
    answers = [ln.rsplit("=", 1)[1].strip() for ln in (target / "kata.txt").read_text().splitlines() if "=" in ln]
    assert answers == ["6", "2", "5", "1", "3", "4"]
