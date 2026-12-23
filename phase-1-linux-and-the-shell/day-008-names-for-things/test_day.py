"""Day 8: Names for Things."""


def test_greeting(box):
    assert box.run("CUSTOMER='Akinyi Atieno' bash /work/0-greeting.sh").check().out == "Karibu, Akinyi Atieno!\n"


def test_dated_name(box):
    today = box.run("date +%F").out.strip()
    assert box.script("1-dated_name.sh").check().out == f"duka-{today}.tar.gz\n"


def test_total(box):
    assert box.run("PRICE=160 QTY=3 bash /work/2-total.sh").check().out == "480\n"
    assert box.run("PRICE=7 QTY=12 bash /work/2-total.sh").check().out == "84\n"


def test_remember(box):
    use = "source /work/3-remember.bashrc"
    path = box.run(f'{use}; echo "$PATH"').check().out.strip().split(":")
    assert path[-1] == "/home/amina/bin"
    assert "/usr/bin" in path, "keep the old folders: start the new value with $PATH"
    assert box.run(f"{use}; duka-help").check().out == "Duka helper\n"
    assert box.run(f"{use}; bash -c 'echo $EDITOR'").check().out == "nano\n", "programs only see exported variables"
    assert box.run(f"{use}; alias logs").check().out == "alias logs='cd /var/log'\n"


def test_safe_copy(box):
    box.run("SRC='my shopping list.txt' bash /work/4-safe_copy.sh").check()
    assert box.run("ls copies").out == "my shopping list.txt\n"


def test_kata_which_one_wins(box):
    assert box.script("kata.sh", "ls").check().out == "/usr/bin\n"
    assert box.run("PATH=$HOME/bin:$PATH bash /work/kata.sh duka-help").check().out == "/home/amina/bin\n"
