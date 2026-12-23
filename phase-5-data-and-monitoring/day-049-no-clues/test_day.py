"""Day 49: No Clues."""

import re


def test_price_sync(server):
    server.script("1-price-sync.sh").check()
    assert server.run("price-sync").check().out == "Prices are up to date, from wholesale\n"


def test_the_crowd(server):
    server.script("2-crowd.sh").check()
    server.run("systemd-analyze verify /etc/systemd/system/till.service; systemctl is-active nginx", user="root").check()
    assert server.wait("nc -z localhost 80", 5)
    pid = server.run("pgrep -f 'nginx: worker' | head -n 1").out.strip()
    limit = server.run(f"awk '/Max open files/ {{print $4}}' /proc/{pid}/limits", user="root").check().out.strip()
    assert int(limit) >= 1024
    report = server.run("ab -q -n 3000 -c 100 http://localhost/", timeout=60).check().out
    assert re.search(r"Failed requests:\s+0\b", report) and "Non-2xx" not in report, report


def test_the_ghost(server):
    old = server.run("systemctl show -p ActiveState --value till").out
    server.script("3-ghost.sh").check()
    assert old == "active\n" == server.run("systemctl is-active till").out
    ghosts = server.run("lsof -nP +L1 | awk '$10 ~ /till.log/'", user="root").out
    assert ghosts == "", "the deleted log is still open"


def test_kata_ghost_hunter(server):
    make = ("import sys, time, os; f = open(sys.argv[1], 'wb'); f.write(b'x' * int(sys.argv[2])); f.flush(); "
            "os.remove(sys.argv[1]); time.sleep(60)")
    server.run("cat > g.py; for f in 'a 3500000' 'b 9000000' 'c 500'; do setsid python3 g.py $f & done; sleep 1", stdin=make)
    want = [f"{server.run(f'pgrep -f "^python3 g.py {name}"').out.strip()} {size} python3" for name, size in (("b", 8), ("a", 3))]
    lines = server.script("kata.sh", user="root").check().lines
    assert [ln for ln in lines if ln.endswith("python3")] == want
