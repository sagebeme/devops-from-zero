"""Day 55: Read It in Puppet."""


def apply(server, name):
    """Apply a manifest. Returns 0 if nothing changed, 2 if something did, and anything else on a mistake."""
    result = server.run(f"puppet apply --detailed-exitcodes /work/{name}", user="root", timeout=120)
    assert result.code in (0, 2), result.out + result.err
    return result.code


def test_answers(target):
    answers = dict(ln.split("=", 1) for ln in (target / "answers.txt").read_text().splitlines() if "=" in ln)
    assert answers == {"packages": "2", "restart_when": "/etc/nginx/conf.d/photos.conf", "order": "user",
                       "every_run": "count the photos"}


def test_broken_is_repaired(server):
    assert apply(server, "broken.pp") == 2
    assert server.run("stat -c '%a %U' /srv/till; cat /srv/till/README", user="root").lines == ["750 otieno", "Saturday till"]
    assert apply(server, "broken.pp") == 0


def test_site(server):
    assert apply(server, "site.pp") == 2
    assert server.wait("curl -s -i http://localhost/ | grep -q X-Served-By", 10)
    assert "Karibu" in server.run("curl -s http://localhost/").out
    assert server.run("systemctl is-enabled nginx").out == "enabled\n"
    assert apply(server, "site.pp") == 0


def test_a_change_restarts_nginx(server):
    apply(server, "site.pp")
    before = server.run("systemctl show -p MainPID --value nginx").out
    server.run("echo '# by hand' >> /etc/nginx/sites-available/duka", user="root").check()
    assert apply(server, "site.pp") == 2
    assert server.run("systemctl show -p MainPID --value nginx").out != before
    assert "by hand" not in server.run("cat /etc/nginx/sites-available/duka").out


def test_style(server):
    for name in ("broken.pp", "site.pp", "kata.pp"):
        assert "{" in server.run(f"cat /work/{name}").out, f"{name} is empty"
        result = server.run(f"puppet-lint --fail-on-warnings /work/{name}")
        assert result.code == 0, result.out


def test_kata_once_is_enough(server):
    assert apply(server, "kata.pp") == 2
    token = server.run("cat /etc/duka-token", user="root").out
    assert len(token.strip()) == 32
    assert server.run("stat -c '%a %U' /etc/duka-token").out == "600 root\n"
    assert apply(server, "kata.pp") == 0
    assert server.run("cat /etc/duka-token", user="root").out == token
