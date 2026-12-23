"""Day 11: The Software Shop. Needs the internet: it downloads from Ubuntu."""


def test_refresh_then_install(box):
    box.script("0-refresh.sh", timeout=180).check()
    assert "Candidate: (none)" not in box.run("apt-cache policy hello").out
    assert "Candidate:" in box.run("apt-cache policy hello").out, "the package list is still empty"
    box.script("1-install.sh", timeout=180).check()
    assert box.run("hello").check().out == "Hello, world!\n"


def test_who_owns(box):
    assert box.script("2-who_owns.sh", "/usr/bin/curl").check().out == "curl\n"
    assert box.script("2-who_owns.sh", "/usr/sbin/nginx").check().out == "nginx\n"


def test_remove(box):
    box.run("apt-get update -qq && apt-get install -y -qq hello", user="root", timeout=180).check()
    box.script("3-remove.sh").check()
    assert box.run("dpkg-query -W -f='${Status}' hello").out in ("", "unknown ok not-installed")


def test_freeze(box):
    box.script("4-freeze.sh").check()
    assert "nginx" in box.run("apt-mark showhold").check().lines


def test_kata_is_it_installed(box):
    assert box.script("kata.sh", "curl").out == "yes\n"
    result = box.script("kata.sh", "no-such-package")
    assert (result.out, result.err) == ("no\n", "")
