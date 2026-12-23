"""Day 7: Ask the Price List."""


def add(box, line):
    box.run(f"echo '{line}' >> /srv/duka/prices.csv", user="root").check()


def test_milk(box):
    assert [ln.split(",")[0] for ln in box.script("0-milk.sh").check().lines] == ["Milk 500ml", "MILK powder 250g"]


def test_not_dairy(box):
    assert box.script("1-not_dairy.sh").check().out.strip() == "10"


def test_suppliers(box):
    names = ["Bidii Traders", "Jua Kali Metals", "Soko Supplies", "Zuri Dairy"]
    assert box.script("2-suppliers.sh").check().lines == names
    add(box, "Bread,bakery,Amani Bakers,65")
    assert box.script("2-suppliers.sh").check().lines == ["Amani Bakers", *names]


def test_cheapest(box):
    assert [ln.split(",")[0] for ln in box.script("3-cheapest.sh").check().lines] == ["Matches", "Candle", "Salt 500g"]


def test_top_supplier(box):
    assert [ln.split() for ln in box.script("4-top_supplier.sh").check().lines] == [["5", "Bidii", "Traders"], ["4", "Zuri", "Dairy"]]
    for i in range(4):
        add(box, f"Pot {i},home,Jua Kali Metals,500")
    assert box.script("4-top_supplier.sh").check().lines[0].split() in (["5", "Bidii", "Traders"], ["5", "Jua", "Kali", "Metals"])


def test_kata_shouting_labels(box):
    assert box.script("kata.sh").check().lines == ["UNGA 2KG", "CHAPATI FLOUR 1KG"]
