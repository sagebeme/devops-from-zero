"""Day 20: What Did It Say?"""

import re


def test_errors_only(server):
    lines = server.script("0-errors_only.sh").check().lines
    assert lines == ["cannot open drawer 1", "cannot open drawer 2"]


def test_how_many_starts(server):
    assert server.script("1-how_many_starts.sh").check().out.strip() == "3"


def test_say_it(server):
    server.script("2-say_it.sh", "milk is low").check()
    server.run("journalctl --sync", user="root")
    assert server.run("journalctl -t duka-shop -p warning -o cat --no-pager", user="root").out == "milk is low\n"
    assert server.run("journalctl -t duka-shop -p err -o cat --no-pager -q", user="root").out == "", "warning, not err"


def test_logrotate(server):
    server.run("install -m 644 /work/3-duka.logrotate /etc/logrotate.d/duka", user="root").check()
    for _ in range(9):
        server.run("echo more >> /var/log/duka/orders.log; logrotate -f /etc/logrotate.d/duka", user="root").check()
    kept = server.run("ls /var/log/duka").check().lines
    assert len([f for f in kept if re.fullmatch(r"orders\.log\.\d+\.gz", f)]) == 7, kept
    rule = re.sub(r"#.*", "", server.run("cat /work/3-duka.logrotate").out)
    assert "daily" in rule
    assert "missingok" in rule


def test_journal_limit(server):
    server.run("install -D -m 644 /work/4-journal.conf /etc/systemd/journald.conf.d/duka.conf", user="root").check()
    shown = server.run("systemd-analyze cat-config systemd/journald.conf", user="root").check().out
    assert re.search(r"^SystemMaxUse=200M$", shown, re.M)
    assert re.search(r"^\[Journal\]$", server.run("cat /work/4-journal.conf").out, re.M), "settings go under [Journal]"


def test_kata_the_last_words(server):
    assert server.script("kata.sh").check().out == "cannot open drawer 2\n"
