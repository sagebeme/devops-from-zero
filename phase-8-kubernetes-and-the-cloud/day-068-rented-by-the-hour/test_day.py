"""Day 68: Rented by the Hour. No cloud account needed."""

PRICES = "item,unit,kes\ncar,hour,2.5\nshelf,month,10\ncrumb,gb,0.3\n"


def test_answers(target):
    text = (target / "answers.txt").read_text()
    answers = [ln.rsplit("=", 1)[1].strip() for ln in text.splitlines() if "=" in ln and not ln.startswith("#")]
    assert answers == ["them", "me", "me", "them", "them", "me", "me"]


def test_bill(box):
    plan = "thing,item,amount,hours\nold shelf,shelf,3,\nmy car,car,2,100\nbread,crumb,1,\nbun,crumb,1,\n"
    box.run("cat > prices", stdin=PRICES).check()
    box.run("cat > plan", stdin=plan).check()
    lines = box.script("bill.sh", "prices", "plan").check().lines
    assert lines[:2] == ["500 my car", "30 old shelf"] and set(lines[2:4]) == {"0 bread", "0 bun"}
    assert lines[4:] == ["531 total"], "add first, and round afterwards"


def test_bill_for_the_real_plan(box):
    lines = box.script("bill.sh", "/work/prices.csv", "/work/plan.csv").check().lines
    assert len(lines) == 9 and lines[-1] == "28768 total"
    assert "test server (nobody uses it at night)" in lines[0] + lines[1]


def test_kata_before_the_invoice(box):
    box.run("printf '2026-02-01 100\\n2026-02-02 50\\n2026-02-03 90\\n' > feb").check()
    fine, over = box.script("kata.sh", "feb", "2240"), box.script("kata.sh", "feb", "2239")
    assert (fine.out, fine.code) == ("forecast 2240\n", 0)
    assert (over.out, over.code) == ("forecast 2240\n", 1)
    box.run("printf '2028-02-01 10\\n' > leap").check()
    assert box.script("kata.sh", "leap", "1000").out == "forecast 290\n"
