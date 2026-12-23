"""Day 6: Pipes and Buckets."""

SALES = "sale 1 KES 160\nsale 2 KES 60\nsale 4 KES 150\n"
COMPLAINTS = "till: sale 3 has no price\ntill: drawer left open\n"


def test_save_the_takings(box):
    result = box.script("0-save_the_takings.sh").check()
    assert box.run("cat takings.txt").out == SALES
    assert result.out == ""
    assert result.err == COMPLAINTS, "the complaints should still reach the screen"


def test_add_a_line(box):
    box.script("1-add_a_line.sh").check()
    assert box.run("cat diary.txt").out == "Opened by Amina\nClosed by Amina\n"


def test_only_complaints(box):
    result = box.script("2-only_complaints.sh").check()
    assert box.run("cat complaints.txt").out == COMPLAINTS
    assert (result.out, result.err) == ("", "")


def test_everything_together(box):
    result = box.script("3-everything_together.sh").check()
    assert sorted(box.run("cat full.log").out.splitlines()) == sorted((SALES + COMPLAINTS).splitlines())
    assert (result.out, result.err) == ("", "")


def test_screen_and_file(box):
    assert box.script("4-screen_and_file.sh").check().out == SALES
    assert box.run("cat history.txt").out == "sale 0 KES 10\n" + SALES, "add to the end; keep what was there"


def test_kata_how_many_sales(box):
    result = box.script("kata.sh").check()
    assert result.out.strip() == "3"
    assert result.err == ""
