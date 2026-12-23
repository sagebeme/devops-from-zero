"""Day 27: Keys, Not Passwords."""

import pytest

SSH = "ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new"
MAKE = "test -f ~/.ssh/duka || ssh-keygen -q -t ed25519 -N '' -C amina@duka -f ~/.ssh/duka"


@pytest.fixture
def given(server):
    """admin-01 with a new key that both servers accept."""
    server.run(MAKE).check()
    for name in ("web-01", "web-02"):
        server.run(f"{SSH} -i ~/.ssh/old_key {name} 'cat >> .ssh/authorized_keys' < ~/.ssh/duka.pub").check()
    return server


def test_make_key(server):
    server.run("rm -f .ssh/duka .ssh/duka.pub").check()
    server.script("0-make_key.sh").check()
    first = server.run("cat .ssh/duka.pub").check().out
    assert first.startswith("ssh-ed25519 ") and first.endswith(" amina@duka\n")
    server.script("0-make_key.sh", stdin="y\n").check()
    assert server.run("cat .ssh/duka.pub").out == first, "a second run replaced your key"


def test_give_key(server):
    server.run(MAKE).check()
    server.script("1-give_key.sh", "web-02").check()
    assert server.run(f"{SSH} -o IdentitiesOnly=yes -i ~/.ssh/duka web-02 hostname").check().out == "web-02\n"


def test_ssh_config(given):
    given.run("install -m 600 /work/2-ssh_config .ssh/config").check()
    try:
        opts = "-o BatchMode=yes -o StrictHostKeyChecking=accept-new"
        assert given.run(f"ssh {opts} shop hostname").check().out == "web-01\n"
        assert given.run(f"ssh {opts} spare hostname").check().out == "web-02\n"
        assert "identityfile ~/.ssh/duka" in given.run("ssh -G spare").out
    finally:
        given.run("rm -f .ssh/config")


def test_ask_everyone(given):
    given.run("printf 'Host *\\n IdentityFile ~/.ssh/duka\\n' > .ssh/config && chmod 600 .ssh/config").check()
    try:
        result = given.script("3-ask_everyone.sh", "web-01", "no-such-server", "web-02").check()
        assert result.lines == ["web-01: web-01", "no-such-server: unreachable", "web-02: web-02"]
    finally:
        given.run("rm -f .ssh/config")


def test_kata_take_back_the_key(server):
    keys = "ssh-ed25519 AAAA1 amina@duka\nssh-ed25519 AAAA2 otieno@laptop\nssh-ed25519 AAAA3 not-otieno@laptop\n"
    server.run("cat > keys && chmod 600 keys", stdin=keys).check()
    server.script("kata.sh", "keys", "otieno@laptop").check()
    assert server.run("cat keys").out == "ssh-ed25519 AAAA1 amina@duka\nssh-ed25519 AAAA3 not-otieno@laptop\n"
    assert server.run("stat -c %a keys").out == "600\n"
