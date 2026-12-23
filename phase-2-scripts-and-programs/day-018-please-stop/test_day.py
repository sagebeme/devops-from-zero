"""Day 18: Please Stop."""

import time


def alive(box, name):
    return box.run(f"pgrep -x {name}").code == 0


def test_ask_nicely(box):
    box.script("0-ask_nicely.sh").check()
    time.sleep(0.5)
    assert not alive(box, "stock-counter")
    assert box.run("test -e /tmp/half-written").code != 0, "it was forced, so it couldn't tidy up"


def test_force_it(box):
    box.script("1-force_it.sh").check()
    time.sleep(0.3)
    assert not alive(box, "label-printer")
    assert alive(box, "stock-counter"), "only the label printer"


def test_ask_then_force(box):
    for name, answer in (("stock-counter", "stopped"), ("label-printer", "forced")):
        pid = box.run(f"pgrep -x {name}").check().out.strip()
        assert box.script("2-ask_then_force.sh", pid).check().out == f"{answer}\n"
        time.sleep(0.2)
        assert not alive(box, name)


def test_tidy_worker(box):
    box.run("nohup bash -c 'bash /work/3-tidy_worker.sh; echo $? > code' > /dev/null 2>&1 &").check()
    time.sleep(1.5)
    assert len(box.run("cat worker.log").out.splitlines()) >= 2
    box.run("kill $(cat worker.pid)").check()
    assert box.wait("test -e /home/amina/code", 2), "it should stop straight away"
    assert box.run("cat code").out == "0\n"
    assert box.run("test -e worker.pid").code != 0
    assert box.run("tail -n 1 worker.log").out == "bye\n"


def test_is_it_alive(box):
    box.run("pgrep -x stock-counter > yes.pid; echo 4000000 > old.pid").check()
    answers = [box.script("4-is_it_alive.sh", f).check().out for f in ("yes.pid", "old.pid", "none.pid")]
    assert answers == ["running\n", "not running\n", "not running\n"]


def test_kata_reload(box):
    box.run("cat > go", stdin="bash /work/kata.sh > out.txt & echo $! > pid; wait $!; echo $? > code\n").check()
    box.run("echo one > message.txt; setsid bash go > /dev/null 2>&1 &").check()
    time.sleep(0.6)
    box.run("echo two > message.txt; kill -HUP $(cat pid)").check()
    time.sleep(0.4)
    box.run("echo three > message.txt; kill -HUP $(cat pid)").check()
    time.sleep(0.4)
    box.run("kill $(cat pid)").check()
    assert box.wait("test -e /home/amina/code", 2)
    assert box.run("cat out.txt code").out == "one\ntwo\nthree\n0\n"
