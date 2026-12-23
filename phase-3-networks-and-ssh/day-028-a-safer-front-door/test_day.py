"""Day 28: A Safer Front Door."""


def test_push_site(server, servers):
    server.script("0-push_site.sh").check()
    listing = "cd /srv/duka/site && find . -type f | sort"
    assert servers["web-02"].run(listing).out == server.run(listing).out
    assert "new prices" in servers["web-02"].run("cat /srv/duka/site/index.html").out


def test_hardening_and_apply(server, servers):
    web = servers["web-02"]
    web.script("2-apply.sh", "/work/1-hardening.conf").check()
    settings = web.run("sshd -T", user="root").check().lines
    for want in ("passwordauthentication no", "kbdinteractiveauthentication no", "permitrootlogin no", "maxauthtries 3"):
        assert want in settings
    refused = server.run("ssh -o BatchMode=yes -o PubkeyAuthentication=no web-02 hostname")
    assert refused.code != 0
    assert "password" not in refused.err.split("denied")[-1], "the running server still offers passwords: reload it"
    assert server.run("ssh -o BatchMode=yes web-02 hostname").check().out == "web-02\n", "your key must still work"


def test_a_typo_changes_nothing(server):
    server.run("echo 'PermitRootLoginn no' > bad.conf").check()
    result = server.script("2-apply.sh", "bad.conf")
    assert result.code != 0
    assert "PermitRootLoginn" in result.err, "did you run sshd -t?"
    server.run("sshd -t && ! test -e /etc/ssh/sshd_config.d/10-duka.conf", user="root").check()


def test_tunnel(server):
    assert server.run("curl -s --max-time 2 http://web-02:8000/").code != 0, "from here, the door is closed"
    server.script("3-tunnel.sh", timeout=15).check()
    assert server.run("curl -s --max-time 3 http://localhost:9000/").check().out == "sugar: 12 bags\n"
    assert server.script("3-tunnel.sh", timeout=15).code != 0, "port 9000 is taken now, so it should fail"


def test_kata_through_the_gate(server):
    settings = server.run("ssh -G -F /work/kata_config stock").check().lines
    assert {"hostname web-02", "user amina", "proxyjump web-01"} <= set(settings)
