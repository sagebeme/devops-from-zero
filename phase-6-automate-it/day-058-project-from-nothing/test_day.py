"""Day 58: Project: From Nothing. The tests run in this order: rebuild, use, repair."""

import re

import pytest

EMPTY = {"db-01": 0, "web-01": 0, "web-02": 0, "lb-01": 0}


def orders(servers):
    return int(servers["db-01"].run("mysql -N -e 'SELECT COUNT(*) FROM duka.orders'", user="root").check().out)


@pytest.fixture(scope="module")
def shop(servers):
    result = servers["control-01"].script("rebuild.sh", timeout=400)
    assert result.code == 0, result.out[-3000:] + result.err
    assert re.fullmatch(r"Open again after \d+ seconds", result.lines[-1])
    return servers


def test_the_shop_is_open_with_its_orders(shop):
    door = "curl -s -o /dev/null -w '%header{x-served-by}\\n' http://lb-01/; "
    assert set(shop["control-01"].run(door * 6).lines) == {"web-01", "web-02"}
    assert orders(shop) == 7
    made = shop["control-01"].run("""curl -s --json '{"product_id": 1, "quantity": 2}' http://lb-01/api/orders""").out
    assert '"total_kes":320' in made and orders(shop) == 8


def test_only_the_right_doors_are_open(shop):
    def reach(source, target, port):
        return shop[source].run(f"nc -z -w 1 {target} {port}").code == 0

    assert reach("web-01", "db-01", 3306) and reach("lb-01", "web-01", 8000) and reach("control-01", "lb-01", 80)
    assert not reach("control-01", "db-01", 3306) and not reach("lb-01", "db-01", 3306)
    assert not reach("control-01", "web-01", 8000) and not reach("web-01", "web-02", 8000)


def test_least_privilege_and_no_plain_secrets(shop, target):
    grants = shop["db-01"].run("mysql -N -e \"SELECT host FROM mysql.user WHERE user = 'duka'\"", user="root").lines
    assert sorted(grants) == sorted([shop["web-01"].ip, shop["web-02"].ip])
    for host in grants:
        text = shop["db-01"].run(f"mysql -N -e \"SHOW GRANTS FOR 'duka'@'{host}'\"", user="root").check().out
        assert not re.search("ALL PRIV|DELETE|DROP|UPDATE", text)
    env = shop["web-01"].run("cat /etc/duka/duka.env", user="root").check().out
    secrets = re.findall(r"^(?:DUKA_TOKEN|DUKA_DB_PASSWORD)=(\S+)$", env, re.M)
    files = [f.read_text() for f in target.rglob("*") if f.is_file()]
    assert len(secrets) == 2 and not any(s in text for s in secrets for text in files)


def test_running_it_again_changes_nothing(shop, play):
    before = orders(shop)
    result, changed = play(shop["control-01"], "site.yml")
    result.check()
    assert {h: n for h, n in changed.items() if h in EMPTY} == EMPTY
    assert orders(shop) == before, "the backup was loaded over newer orders"


def test_a_ruined_server_comes_back(shop, play):
    ruin = "systemctl disable --now duka; rm -rf /srv/duka /etc/duka /etc/systemd/system/duka.service; userdel duka; ufw --force reset"
    shop["web-02"].run(ruin, user="root")
    play(shop["control-01"], "site.yml")[0].check()
    assert shop["lb-01"].wait("curl -sf http://web-02:8000/readyz", 20)
    assert shop["control-01"].run("nc -z -w 1 web-02 8000").code != 0


def test_kata_one_at_a_time(shop, play):
    ask = "while true; do curl -s -m 5 -o /dev/null -w '%{http_code}\\n' http://lb-01/; sleep 0.05; done > /tmp/codes"
    shop["control-01"].run("cat > /tmp/ask.sh; setsid bash /tmp/ask.sh > /dev/null 2>&1 &", stdin=ask).check()
    result, _ = play(shop["control-01"], "kata.yml", "-e shop_version=2.0")
    codes = shop["control-01"].run("pkill -f '^bash /tmp/ask'; cat /tmp/codes").lines
    result.check()
    assert len(codes) > 50 and set(codes) == {"200"}, f"{sum(c != '200' for c in codes)} of {len(codes)} customers saw an error"
    for _ in range(4):
        assert "Version 2.0" in shop["control-01"].run("curl -s http://lb-01/").out
