"""Day 2: Moving Day."""


def test_make_folders(box):
    box.script("0-make_folders.sh").check()
    box.script("0-make_folders.sh").check()
    box.run("test -d inbox/site/photos && test -d inbox/site/prices").check()


def test_back_up(box):
    box.script("1-back_up.sh").check()
    assert box.run("cat inbox/paper-backup/2025/prices.txt").check().out == "old\n", "folders inside must be copied too"
    assert box.run("ls inbox/paper").check().lines == ["2025", "prices.txt"], "a copy leaves the original where it was"


def test_sort_photos(box):
    box.script("2-sort_photos.sh").check()
    assert box.run("ls -1 inbox/photos").check().lines == ["front-door.png", "logo.png", "shelf photo.png"]
    assert box.run("ls inbox/*.png").code != 0, "the photos should have moved, not been copied"


def test_clear_drafts(box):
    box.script("3-clear_drafts.sh").check()
    left = box.run("ls inbox").check().lines
    assert "draft.tmp" not in left
    assert "tmp-prices.txt" in left, "tmp-prices.txt doesn't end in .tmp, so it should still be there"
    assert "notes.txt" in left


def test_signpost(box):
    box.script("4-signpost.sh").check()
    assert box.run("readlink inbox/today").check().out == "/home/amina/inbox/paper\n"
    assert "Unga" in box.run("cat inbox/today/prices.txt").check().out


def test_kata_one_of_each(box, target):
    box.script("kata.sh").check()
    assert box.run("ls shop/2026").check().lines == [f"{m:02}" for m in range(1, 13)]
    code = [line for line in (target / "kata.sh").read_text().splitlines() if not line.startswith("#")]
    assert sum(line.count("mkdir") for line in code) == 1, "one mkdir command"
