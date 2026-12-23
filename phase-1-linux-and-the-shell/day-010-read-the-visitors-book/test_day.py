"""Day 10: Read the Visitors' Book."""

LOG = "/var/log/duka/access.log"


def add(box, ip="192.0.2.1", time="23:00:00", page="/", status=200, size=1000000):
    line = f'{ip} - - [14/Mar/2026:{time} +0300] "GET {page} HTTP/1.1" {status} {size} "-" "Firefox"'
    box.run(f"cat >> {LOG}", user="root", stdin=line + "\n").check()


def test_visitors(box):
    assert box.script("0-visitors.sh").check().lines == ["192.0.2.88", "198.51.100.23", "198.51.100.4", "203.0.113.7"]


def test_missing_pages(box):
    assert box.script("1-missing_pages.sh").check().lines == ["/favicon.ico", "/old-prices"]
    add(box, page="/a", status=404)
    add(box, page="/404", status=200)
    assert box.script("1-missing_pages.sh").check().lines == ["/a", "/favicon.ico", "/old-prices"]


def test_our_fault(box):
    assert box.script("2-our_fault.sh").check().out == "2\n"
    box.run(f"sed -i '/checkout/d' {LOG}", user="root").check()
    assert box.script("2-our_fault.sh").check().out == "0\n"


def test_megabytes(box):
    assert box.script("3-megabytes.sh").check().out == "1.9\n"
    add(box)
    assert box.script("3-megabytes.sh").check().out == "2.9\n"


def test_by_status(box):
    assert box.script("4-by_status.sh").check().lines == ["200 4", "301 1", "404 3", "500 1", "502 1"]


def test_kata_rush_hour(box):
    assert box.script("kata.sh").check().out == "09\n"
    for _ in range(6):
        add(box)
    assert box.script("kata.sh").check().out == "23\n"
