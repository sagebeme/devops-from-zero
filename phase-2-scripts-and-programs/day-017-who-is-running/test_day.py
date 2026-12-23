"""Day 17: Who's Running?"""

import time


def test_find_the_till(box):
    pid = box.script("0-find_the_till.sh").check().out.strip()
    assert box.run(f"cat /proc/{pid}/comm").check().out == "till-sync\n"


def test_greediest(box):
    time.sleep(1)
    pid = box.script("1-greediest.sh").check().out.strip()
    assert box.run(f"cat /proc/{pid}/comm").check().out == "photo-resizer\n"


def test_who_started_it(box):
    box.run("cat > family <<'E'\n#!/bin/bash\nsleep 30 &\necho $! > child.pid\nwait\nE\nchmod +x family").check()
    box.run("nohup ./family > /dev/null 2>&1 &").check()
    time.sleep(0.5)
    assert box.script("2-who_started_it.sh", box.run("cat child.pid").out.strip()).check().out == "family\n"


def test_in_the_background(box):
    start = time.monotonic()
    box.script("3-in_the_background.sh").check()
    assert time.monotonic() - start < 10, "it waited for the job"
    time.sleep(0.3)
    assert box.run("ps -o cmd= -p $(cat count.pid)").check().out.strip().endswith("/srv/duka/count-stock")
    assert box.run("cat count.log").out == "counting\n"


def test_all_at_once(box):
    start = time.monotonic()
    assert box.script("4-all_at_once.sh").check().out == "done\n"
    assert time.monotonic() - start < 3.5, "they ran one after another"
    assert sorted(box.run("cat /tmp/shelves").out.splitlines()) == [f"shelf {s} ok" for s in "abcd"]


def test_kata_head_count(box):
    box.run("useradd zuri && (sudo -u zuri sleep 60 > /dev/null 2>&1 &)", user="root").check()
    time.sleep(0.3)
    rows = [ln.split() for ln in box.script("kata.sh").check().lines]
    assert {"zuri", "root", "amina"} <= {r[0] for r in rows}
    assert dict(rows)["zuri"] == "1"
    assert rows == sorted(rows, key=lambda r: (-int(r[1]), r[0]))
