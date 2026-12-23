"""Day 1: Your First Server."""


def test_where_am_i(box):
    assert box.script("0-where_am_i.sh").check().out == "/home/amina\n"
    assert box.run("cd /srv/duka && bash /work/0-where_am_i.sh").check().out == "/srv/duka\n", "it must work in any folder"


def test_look_in_the_shop(box):
    out = box.script("1-look_in_the_shop.sh").check().out
    assert ".settings" in out, "hidden files are missing: which option shows all?"
    assert "notice.txt" in out
    assert "root" in out, "the long form shows each file's owner"


def test_go_to_stock(box):
    assert box.script("2-go_to_stock.sh").check().lines == ["/srv/duka/stock", "shelf-a.txt", "shelf-b.txt"]


def test_what_is_this(box):
    assert "gzip compressed data" in box.script("3-what_is_this.sh").check().out


def test_kata_name_badge(box):
    assert box.script("kata.sh").check().out == "amina@web-01\n"
    assert box.script("kata.sh", user="root").check().out == "root@web-01\n", "don't type the name in; ask for it"
