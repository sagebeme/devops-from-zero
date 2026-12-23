"""Day 54: Secrets and Boxes."""

import re

import pytest

WEBS = {"web-01": "Duka Letu", "web-02": "Duka Letu Mpya"}


@pytest.fixture(scope="module")
def token(servers, play):
    """Run the playbook with --diff. Returns the shop's token, read on the server, after checking that nothing showed it."""
    result, _ = play(servers["control-01"], "site.yml", "--diff", "-v")
    result.check()
    value = servers["web-01"].run("sed -n 's/^DUKA_TOKEN=//p' /etc/duka/duka.env", user="root").check().out.strip()
    assert len(value) >= 8, "the shop needs a token"
    assert value not in result.out + result.err, "the token was on the screen"
    return value


@pytest.mark.parametrize("web, name", WEBS.items())
def test_the_shop_runs_with_its_own_name(servers, token, web, name):
    control = servers["control-01"]
    assert control.wait(f"curl -s http://{web}:8000/ | grep -q '<h1>{name}</h1>'", 10)
    assert servers[web].run("systemctl is-enabled duka").out == "enabled\n"
    assert servers[web].run("stat -c '%a %U' /etc/duka/duka.env /srv/duka/data", user="root").lines == ["600 root", "750 duka"]
    assert set(servers[web].run("ps -o user= -C gunicorn").out.split()) == {"duka"}


def test_the_token_works_and_is_needed(servers, token):
    ask = "curl -s -o /dev/null -w '%{http_code}' http://web-01:8000/api/orders"
    assert servers["control-01"].run(ask).out == "401"
    assert servers["control-01"].run(f"{ask} -H 'Authorization: Bearer {token}'").out == "200"


def test_no_secret_in_the_files(target, token):
    files = [f.read_text() for f in target.rglob("*") if f.is_file()]
    assert not any(token in text for text in files), "the token is in your files, in plain text"
    assert any(re.search(r"shop_token: !vault \|\s+\$ANSIBLE_VAULT;", text) for text in files)


def test_the_second_run_and_a_new_port(servers, token, play):
    assert play(servers["control-01"], "site.yml")[1] == {"web-01": 0, "web-02": 0}
    play(servers["control-01"], "site.yml", "-e shop_port=8100", "--limit web-01")[0].check()
    assert servers["control-01"].wait("curl -s http://web-01:8100/healthz", 10), "a new port must restart the shop"


def test_no_bad_habits(servers, token):
    lint = servers["control-01"].run("cd ~/play && ansible-lint --offline site.yml", timeout=120)
    assert lint.code == 0, lint.out


def test_kata_leak_check(box):
    box.run("""mkdir -p r/.git r/sub && cd r && echo 'password=x' > .git/config
printf 'name: duka\\ndb_password: tembo5\\nshop_token: !vault |\\n  3431\\n' > a.yml
printf 'API_SECRET=abc\\nTOKEN=\\nDUKA_TOKEN={{ shop_token }}\\n# choose a good password\\n' > sub/b.env""").check()
    result = box.script("kata.sh", "r")
    assert (sorted(result.lines), result.code) == (["r/a.yml:2", "r/sub/b.env:1"], 1)
    box.run("rm r/sub/b.env; sed -i 2d r/a.yml").check()
    clean = box.script("kata.sh", "r")
    assert (clean.out, clean.code) == ("", 0)
