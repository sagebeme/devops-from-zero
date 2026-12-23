"""Day 14: It Depends."""


def test_open_or_closed(box):
    answers = {h: box.script("0-open_or_closed.sh", str(h)).check().out.strip() for h in (0, 6, 7, 12, 20, 21, 23)}
    assert answers == {0: "closed", 6: "closed", 7: "open", 12: "open", 20: "open", 21: "closed", 23: "closed"}


def test_what_is_it(box):
    box.run("touch 'a file' && mkdir 'a folder'").check()
    assert [box.script("1-what_is_it.sh", p).check().out.strip() for p in ("a file", "a folder", "no")] == ["file", "folder", "missing"]


def test_till(box):
    assert box.script("2-till.sh", "start").check().out == "till started\n"
    assert box.script("2-till.sh", "stop").check().out == "till stopped\n"
    assert box.script("2-till.sh", "restart").check().out == "till stopped\ntill started\n"
    for args in (["dance"], []):
        result = box.script("2-till.sh", *args)
        assert (result.code, result.out) == (2, "")
        assert "sage" in result.err


def test_disk_level(box):
    def level(value):
        result = box.script("3-disk_level.sh", value)
        return result.out.strip(), result.code

    assert level("5") == ("OK", 0)
    assert level("79") == ("OK", 0)
    assert level("80") == ("WARNING", 1)
    assert level("90") == ("CRITICAL", 2)
    assert level("100") == ("CRITICAL", 2)
    assert level("87%") == ("UNKNOWN", 3)


def test_kata_delivery_fee(box):
    cases = {("3", "500"): "100", ("5", "2999"): "100", ("6", "500"): "200", ("10", "2999"): "200", ("10", "3000"): "0",
             ("1", "5000"): "0", ("11", "9000"): "too far"}
    assert {k: box.script("kata.sh", *k).check().out.strip() for k in cases} == cases
