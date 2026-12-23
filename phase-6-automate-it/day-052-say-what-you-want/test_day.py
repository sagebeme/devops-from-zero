"""Day 52: Say What You Want."""

import pytest

WEBS = ["web-01", "web-02"]


@pytest.fixture(scope="module")
def first(servers, play):
    """The first run on empty servers, after a --check that must change nothing."""
    look, _ = play(servers["control-01"], "site.yml", "--check")
    assert servers["web-01"].run("ls /etc/nginx/sites-available/duka").code != 0, "--check must change nothing"
    result, changed = play(servers["control-01"], "site.yml")
    result.check()
    return changed


def test_both_servers_show_the_page(servers, first):
    assert set(first) == set(WEBS) and all(first.values())
    for web in WEBS:
        assert servers["control-01"].wait(f"curl -s -i http://{web}/ | grep -q 'X-Served-By: {web}'", 5)
        assert "Karibu" in servers["control-01"].run(f"curl -s http://{web}/").out
        assert servers[web].run("systemctl is-enabled nginx").out == "enabled\n"


def test_the_second_run_changes_nothing(servers, first, play):
    result, changed = play(servers["control-01"], "site.yml")
    result.check()
    assert changed == {"web-01": 0, "web-02": 0}


def test_it_repairs_drift(servers, first, play):
    servers["web-02"].run("echo hacked > /var/www/html/index.html; systemctl stop nginx", user="root").check()
    result, changed = play(servers["control-01"], "site.yml")
    result.check()
    assert changed == {"web-01": 0, "web-02": 2}
    assert "Karibu" in servers["control-01"].run("curl -s http://web-02/").out


def test_no_bad_habits(servers, first):
    lint = servers["control-01"].run("cd ~/play && ansible-lint --offline site.yml", timeout=120)
    assert lint.code == 0, lint.out


def test_kata_staff_changes(servers, play):
    for _ in range(2):
        result, changed = play(servers["control-01"], "kata.yml")
        result.check()
    assert changed == {"web-01": 0, "web-02": 0}
    for web in WEBS:
        look = "stat -c '%a %U' /home/wanjiru/.ssh /home/wanjiru/.ssh/authorized_keys; id -nG wanjiru; id barasa; ls -d /home/barasa"
        lines = servers[web].run(look, user="root").lines
        assert lines[:2] == ["700 wanjiru", "600 wanjiru"] and "sudo" in lines[2] and len(lines) == 3
