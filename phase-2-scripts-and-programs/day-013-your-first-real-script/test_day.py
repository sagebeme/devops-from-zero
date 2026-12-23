"""Day 13: Your First Real Script."""


def test_hello_runs_by_its_own_name(box):
    box.run("cp /work/0-hello.sh hello && chmod +x hello").check()
    assert box.run("head -n 1 hello").out.startswith("#!"), "the first line should be a shebang"
    assert box.run("./hello").check().out == "Duka Letu is open\n"


def test_have_we_got(box):
    def ask(item):
        result = box.script("1-have_we_got.sh", item)
        assert result.out == "", "print nothing: the exit code is the answer"
        return result.code

    assert ask("sugar") == 0
    assert ask("tea") == 1
    assert ask("milk") == 1, "'milk powder' is not 'milk'"
    assert ask("soap (blue)") == 0


def test_needs_a_file(box):
    missing = box.script("2-needs_a_file.sh", "nothing.txt")
    assert (missing.code, missing.out) == (3, "")
    assert missing.err.strip(), "say what's wrong, on standard error"
    assert box.script("2-needs_a_file.sh", "stock.txt").check().out.strip() == "3"


def test_fix_me(box):
    box.run("shellcheck /work/3-fix_me.sh").check()
    box.run("mkdir 'new shop' && echo hi > 'price list.txt'").check()
    assert box.script("3-fix_me.sh", "/home/amina/price list.txt", "/home/amina/new shop").check().out == "Copied price list.txt\n"
    assert box.run("cat 'new shop/price list.txt'").check().out == "hi\n"


def test_from_windows(box):
    assert box.run("./open.sh").code != 0
    box.script("4-from_windows.sh", "/home/amina/open.sh").check()
    assert box.run("./open.sh").check().out == "Duka Letu is open\n"


def test_kata_and_or(box, target):
    assert box.script("kata.sh").check().out == "shop is up\n"
    box.run("printf '#!/usr/bin/env bash\\nexit 1\\n' > /srv/duka/health", user="root").check()
    assert box.script("kata.sh").check().out == "shop is down\n"
    code = [ln for ln in (target / "kata.sh").read_text().splitlines() if not ln.startswith("#")]
    assert not any(ln.strip().startswith("if ") for ln in code), "no if today"
