"""Day 9: Find the Pattern."""


def test_local_numbers(box):
    assert box.script("0-local_numbers.sh").check().lines == ["0712345678", "0112345678"]


def test_order_numbers(box):
    assert box.script("1-order_numbers.sh").check().lines == ["DL-10442", "DL-10450", "DL-10451"]


def test_international(box):
    assert box.script("2-international.sh").check().lines == [
        "+254712345678", "+254712345678", "+254112345678", "+2547123", "call me", "90712345678", "+254812345678",
        "+254722000111 (shop)"]


def test_new_port(box):
    before = box.run("cat shop.conf").out
    box.script("3-new_port.sh").check()
    assert box.run("cat shop.conf").out == before.replace("\nport = 80\n", "\nport = 8080\n")
    box.run("sed -i 's/^port = .*/port = 443/' shop.conf").check()
    box.script("3-new_port.sh").check()
    assert "\nport = 8080\n" in box.run("cat shop.conf").out, "it must work whatever the old port was"


def test_no_comments(box):
    assert box.script("4-no_comments.sh").check().lines == ["name = Duka Letu", "report = daily", "port = 80"]


def test_kata_hide_the_number(box):
    lines = box.script("kata.sh").check().lines
    assert lines[0] == "0712****78"
    assert lines[2] == "0112****78"
    assert lines[1] == "+254712345678"
    assert lines[3:6] == ["07123", "call me", "90712345678"]
