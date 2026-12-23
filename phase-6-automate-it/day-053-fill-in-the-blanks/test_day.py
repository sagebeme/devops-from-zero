"""Day 53: Fill In the Blanks."""

import json

import pytest

SHOPS = {"duka": "Karibu Duka Letu", "mama": "Mama Mboga", "fundi": "Fundi Viatu"}


@pytest.fixture(scope="module")
def site(servers, play):
    result, _ = play(servers["control-01"], "site.yml")
    result.check()
    return servers


def page(servers, web, name):
    return servers["control-01"].run(f"curl -s -H 'Host: {name}.duka.test' http://{web}/")


def reloads(server):
    return int(server.run("journalctl -u nginx -o cat | grep -c '^Reloaded'", user="root").out)


def test_every_shop_on_every_server(site):
    assert site["control-01"].wait("curl -s -H 'Host: duka.duka.test' http://web-01/ | grep -q Karibu", 10)
    for web in ("web-01", "web-02"):
        for name, greeting in SHOPS.items():
            assert greeting in page(site, web, name).out
        assert page(site, web, "stranger").code == 52  # curl: "empty reply from server"


def test_nothing_changed_nothing_reloaded(site, play):
    before = reloads(site["web-01"])
    result, changed = play(site["control-01"], "site.yml")
    result.check()
    assert changed == {"web-01": 0, "web-02": 0} and reloads(site["web-01"]) == before


def test_the_list_decides(site, play):
    more = json.dumps({"shops": [{"name": n, "greeting": g} for n, g in {**SHOPS, "kinyozi": "Kinyozi Smart"}.items()]})
    before = reloads(site["web-01"])
    result, _ = play(site["control-01"], "site.yml", f"-e '{more}'")
    result.check()
    assert site["control-01"].wait("curl -s -H 'Host: kinyozi.duka.test' http://web-01/ | grep -q Smart", 5)
    assert reloads(site["web-01"]) == before + 1, "one reload, however much changed"


def test_a_broken_setting_stops_the_play(site, play):
    broken = json.dumps({"shops": [{"name": "duka; nonsense", "greeting": "x"}]})
    before = reloads(site["web-01"])
    result, _ = play(site["control-01"], "site.yml", f"-e '{broken}'")
    assert result.code != 0 and reloads(site["web-01"]) == before
    assert "Karibu" in page(site, "web-01", "duka").out
    play(site["control-01"], "site.yml")


def test_no_bad_habits(site):
    lint = site["control-01"].run("cd ~/play && ansible-lint --offline site.yml", timeout=120)
    assert lint.code == 0, lint.out


def test_kata_the_door_knows_everyone(site, play):
    result, _ = play(site["control-01"], "kata.yml")
    result.check()
    settings = site["lb-01"].run("cat /etc/haproxy/haproxy.cfg").out
    assert "server web-01 " in settings and "server web-02 " in settings
    assert site["control-01"].wait("curl -s -H 'Host: duka.duka.test' http://lb-01/ | grep -q Karibu", 10)
    assert play(site["control-01"], "kata.yml")[1] == {"lb-01": 0}
