"""Day 3: Read the Manual."""

LOG = "/var/log/duka/sales.log"


def test_first_sales(box):
    lines = box.script("0-first_sales.sh").check().lines
    assert [line.split()[2] for line in lines] == ["001", "002", "003"]


def test_latest_sale(box):
    assert [line.split()[2] for line in box.script("1-latest_sale.sh").check().lines] == ["240"]
    box.run(f"echo '2026-03-02 sale 241 KES 99' >> {LOG}", user="root").check()
    assert box.script("1-latest_sale.sh").check().out == "2026-03-02 sale 241 KES 99\n"


def test_how_many(box):
    assert box.script("2-how_many.sh").check().out.strip() == "240"


def test_skip_the_heading(box):
    assert box.script("3-skip_the_heading.sh").check().lines == ["Unga 2kg,160", "Sugar 1kg,150", "Milk 500ml,60"]
    box.run("echo 'Bread,65' >> /srv/duka/prices.csv", user="root").check()
    assert box.script("3-skip_the_heading.sh").check().lines[-1] == "Bread,65", "it must work when the list grows"


def test_biggest_first(box):
    assert box.script("4-biggest_first.sh").check().lines == ["access.log", "sales.log", "errors.log"]


def test_kata_line_seven(box):
    assert [line.split()[2] for line in box.script("kata.sh").check().lines] == ["007"]
