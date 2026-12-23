"""Day 4: Who Can Read This?"""


def mode(box, path):
    return box.run(f"stat -c %a office/{path}").check().out.strip()


def test_make_it_run(box):
    box.script("0-make_it_run.sh").check()
    assert box.run("office/open_shop.sh").check().out == "Duka Letu is open\n"
    assert mode(box, "open_shop.sh") == "744", "only the owner's execute permission should change"


def test_hide_wages(box):
    box.script("1-hide_wages.sh").check()
    assert mode(box, "wages.txt") == "600"
    assert box.run("cat /home/amina/office/wages.txt", user="otieno").code != 0


def test_share_rota(box):
    box.script("2-share_rota.sh").check()
    assert mode(box, "rota.txt") == "640"


def test_lock_the_drawer(box):
    box.script("3-lock_the_drawer.sh").check()
    assert mode(box, "drawer") == "750"


def test_tidy_up(box):
    box.script("4-tidy_up.sh").check()
    assert [mode(box, f"archive/{p}") for p in (".", "2025", "2025/march")] == ["755"] * 3
    assert [mode(box, f"archive/{p}") for p in ("list.txt", "2025/march/list.txt")] == ["644"] * 2


def test_kata_say_it_in_numbers(box):
    box.run("touch a 'b c' && chmod 640 a && chmod 751 'b c'").check()
    assert box.script("kata.sh", "a").check().out == "640\n"
    assert box.script("kata.sh", "b c").check().out == "751\n", 'names can have spaces: write "$1" with the quotes'
