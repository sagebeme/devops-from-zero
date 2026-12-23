"""Day 26: Talk to a Website."""

SHOP = "http://web-02:8000"


def test_status(server):
    codes = {p: server.script("0-status.sh", p).out.strip()
             for p in (f"{SHOP}/", f"{SHOP}/nothing", f"{SHOP}/shop", "http://web-02:81/")}
    assert list(codes.values()) == ["200", "404", "301", "000"]


def test_names(server):
    assert server.script("1-names.sh", "dairy").check().lines == ["Milk 500ml", "Yoghurt"]
    assert server.script("1-names.sh", "home").check().lines == ["Soap"]


def test_order_and_count(server):
    def count():
        return int(server.run("DUKA_TOKEN=practice-only bash /work/3-orders.sh").check().out)

    before = count()
    assert server.script("2-order.sh", "1", "3").check().out.strip() == "480"
    assert count() == before + 1
    for bad in (("99", "1"), ("1", "0")):
        assert server.script("2-order.sh", *bad).code != 0
    assert count() == before + 1


def test_a_wrong_token_fails(server):
    result = server.run("DUKA_TOKEN=wrong bash /work/3-orders.sh")
    assert result.code != 0
    assert server.run("DUKA_TOKEN=practice-only bash /work/3-orders.sh").check().out.strip().isdigit()


def test_where_did_it_go(server):
    assert server.script("4-where_did_it_go.sh", f"{SHOP}/shop").check().out.strip() == f"{SHOP}/"


def test_kata_the_dearest_thing(server):
    assert server.script("kata.sh").check().out == "Unga 2kg\n"
