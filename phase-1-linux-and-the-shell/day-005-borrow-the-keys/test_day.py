"""Day 5: Borrow the Keys."""

import pytest


@pytest.fixture
def hired(box):
    """A server where the group and the user already exist."""
    box.run("groupadd web && useradd -m -s /bin/bash -G cashiers wanjiru", user="root").check()
    return box


def test_add_group_and_user(box):
    box.script("0-add_group_and_user.sh").check()
    box.run("getent group web").check()
    assert box.run("getent passwd wanjiru").check().out.strip().endswith(":/home/wanjiru:/bin/bash")
    box.run("test -d /home/wanjiru").check()


def test_join_the_group(hired):
    hired.script("1-join_the_group.sh").check()
    groups = hired.run("id -nG wanjiru").check().out.split()
    assert "web" in groups
    assert "cashiers" in groups, "she lost her other group: -G needs -a with it"


def test_hand_over_the_site(hired):
    hired.script("2-hand_over_the_site.sh").check()
    owners = hired.run("stat -c %U:%G /srv/duka/site /srv/duka/site/index.html /srv/duka/site/photos/shop.txt").check().lines
    assert owners == ["wanjiru:web"] * 3


def test_one_job_only(hired):
    hired.run("visudo -cf /work/3-one_job_only", user="root").check()
    hired.run("install -m 440 /work/3-one_job_only /etc/sudoers.d/wanjiru", user="root").check()
    assert hired.run("sudo -n -l /usr/bin/systemctl reload nginx", user="wanjiru").code == 0
    assert hired.run("sudo -n -l /usr/bin/systemctl stop nginx", user="wanjiru").code != 0, "she should only be able to reload"
    assert hired.run("sudo -n -l /usr/bin/cat /etc/shadow", user="wanjiru").code != 0


def test_install_the_rule(hired):
    hired.script("4-install_the_rule.sh").check()
    assert hired.run("sudo stat -c %a:%U /etc/sudoers.d/wanjiru").check().out == "440:root\n"
    code = [ln for ln in (hired.run("cat /work/4-install_the_rule.sh").out).splitlines() if not ln.startswith("#")]
    assert any("visudo" in ln for ln in code), "check the file with visudo before installing it"


def test_kata_who_has_a_real_shell(hired):
    assert hired.script("kata.sh").check().lines == ["amina", "root", "wanjiru"]
    hired.run("useradd -s /bin/bash akinyi && useradd -s /usr/sbin/nologin printer", user="root").check()
    assert hired.script("kata.sh").check().lines == ["akinyi", "amina", "root", "wanjiru"]
