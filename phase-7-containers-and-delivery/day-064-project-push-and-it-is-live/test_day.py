"""Day 64: Project: Push, and It's Live. The tests run in this order."""

import pytest

SHOP = "cd ~/shop && "


@pytest.fixture(scope="module")
def pair(servers):
    dev, web = servers["dev-01"], servers["web-01"]
    for _ in range(2):
        web.script("setup-server.sh").check()
    dev.run(SHOP + "git remote add live deploy@web-01:/srv/git/shop.git").check()
    return dev, web


def push(dev, edit, message, branch="main"):
    """Change the code with a line of Bash, commit, and push. Returns the push's Result."""
    dev.run(f"{SHOP}{edit} && git commit -qam '{message}'").check()
    return dev.run(f"{SHOP}git push live {branch} 2>&1", timeout=90)


def live(dev):
    return dev.run("curl -s http://web-01/").out


def test_the_first_push_opens_the_shop(pair):
    dev, web = pair
    result = push(dev, "sed -i 's/<h1>/<h1>Karibu /' duka.py", "Say karibu")
    assert "remote: " in result.out and "Karibu Duka Letu" in live(dev), result.out
    commit = dev.run(SHOP + "git rev-parse --short=7 HEAD").out.strip()
    assert f"Version {commit}" in live(dev)


def test_a_red_test_stops_it(pair):
    dev, web = pair
    before = live(dev)
    push(dev, "sed -i 's/row\\[0\\] \\* quantity/row[0] + quantity/' duka.py", "Oops")
    assert before == live(dev) != ""
    assert len(web.run("ls /srv/duka/releases").lines) == 1


def test_a_sick_version_goes_back(pair):
    dev, web = pair
    before = live(dev)
    sick = r"""git revert --no-edit HEAD && printf 'import sys\nif "gunicorn" in sys.argv[0]:\n    sys.exit(1)\n' >> duka.py"""
    push(dev, sick, "Works on my machine")
    assert dev.wait("curl -s http://web-01/ | grep -q Karibu", 10) and live(dev) == before


def test_other_branches_do_nothing(pair):
    dev, web = pair
    before = live(dev)
    dev.run(SHOP + "git revert --no-edit HEAD && git switch -qc idea").check()
    push(dev, "sed -i 's/Karibu/Idea/' duka.py", "An idea", "idea")
    assert live(dev) == before != ""
    dev.run(SHOP + "git switch -q main").check()


def test_five_releases_are_kept_and_kata(pair):
    dev, web = pair
    for i in range(6):
        web.run("systemctl reset-failed duka", user="root").check()   # systemd refuses a sixth restart within 10 seconds
        push(dev, f"sed -i 's/<h1>Karibu[0-9 ]*/<h1>Karibu {i} /' duka.py", f"Change {i}").check()
    assert "Karibu 5" in live(dev)
    assert len(web.run("ls /srv/duka/releases").lines) == 5
    commit = dev.run(SHOP + "git rev-parse --short=7 HEAD").out.strip()
    dev.run(SHOP + "git commit -q --allow-empty -m Later && git commit -q --allow-empty -m 'Even later'").check()
    assert dev.run(SHOP + "bash /work/kata.sh web-01").check().lines == [f"{commit} Change 5", "2 commits waiting"]


def test_the_robot_has_few_rights(pair):
    dev, web = pair
    assert web.run("ps -o user= -C gunicorn | sort -u").out.strip() == "duka"
    rights = web.run("sudo -l -U deploy", user="root").out
    assert "systemctl restart duka" in rights and rights.count("NOPASSWD") == 1 and "ALL) NOPASSWD: ALL" not in rights
    assert web.run("sudo -n cat /etc/shadow", user="deploy").code != 0
