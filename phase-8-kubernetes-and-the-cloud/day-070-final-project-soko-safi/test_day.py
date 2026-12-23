"""Day 70: Final Project: Soko Safi. The tests follow the letter, and run in this order."""

import re

import pytest

WEB = "curl -s -m 5 --cacert ~/tls/soko.crt"
SERVERS = ("db-01", "web-01", "web-02", "lb-01", "mon-01")


@pytest.fixture(scope="module")
def soko(servers):
    result = servers["control-01"].script("build.sh", timeout=500)
    assert result.code == 0, result.out[-3000:] + result.err
    return servers


@pytest.fixture(scope="module")
def customer(soko):
    return soko["control-01"]


def orders(soko):
    return int(soko["db-01"].run("mysql -N -e 'SELECT COUNT(*) FROM duka.orders'", user="root").check().out)


def order(customer):
    return customer.run(f"""{WEB} --json '{{"product_id": 1, "quantity": 2}}' https://soko.test/api/orders""").out


def test_wish_1_https(soko, customer):
    assert "Unga 2kg" in customer.run(f"{WEB} https://soko.test/").check().out
    assert customer.run("curl -s -o /dev/null -w '%{http_code} %{redirect_url}' http://soko.test/x").out == "301 https://soko.test/x"
    pem = soko["lb-01"].run("grep -rlE 'BEGIN.* PRIVATE KEY' /etc/haproxy | xargs stat -c '%a %U'", user="root").lines
    assert pem and all(re.fullmatch("[46]00 (root|haproxy)", line) for line in pem)


def test_wish_2_one_dies(soko, customer):
    soko["web-01"].run("systemctl stop duka", user="root").check()
    customer.run("sleep 3")
    codes = customer.run(f"for i in $(seq 10); do {WEB} -o /dev/null -w '%{{http_code}}\\n' https://soko.test/; done").lines
    soko["web-01"].run("systemctl start duka", user="root").check()
    assert codes == ["200"] * 10
    assert customer.wait(f"{WEB} -o /dev/null -w '%header{{x-served-by}}' https://soko.test/ | grep -q web-01", 15, user="amina")


def test_wish_3_orders_stay(soko, customer):
    assert '"total_kes":320' in order(customer)
    before = orders(soko)
    soko["db-01"].run("systemctl restart mysql", user="root").check()
    assert orders(soko) == before >= 1
    for host in soko["db-01"].run("mysql -N -e \"SELECT host FROM mysql.user WHERE user = 'duka'\"", user="root").check().lines:
        rights = soko["db-01"].run(f"mysql -N -e \"SHOW GRANTS FOR 'duka'@'{host}'\"", user="root").out
        assert not re.search("ALL PRIV|DELETE|DROP|UPDATE", rights)


def test_wish_4_a_backup_that_was_tried(soko):
    db = soko["db-01"]
    assert db.run("systemctl is-enabled shop-backup.timer; systemctl is-active shop-backup.timer").lines == ["enabled", "active"]
    assert "02:00" in db.run("systemctl cat shop-backup.timer").out
    db.run("mkdir -p /var/backups/shop; touch -d '20 days ago' /var/backups/shop/shop-old.sql.gz", user="root").check()
    db.run("systemctl start shop-backup.service", user="root", timeout=90).check()
    files = db.run("ls /var/backups/shop", user="root").lines
    assert len(files) == 1 and re.fullmatch(r"shop-20.+\.sql\.gz", files[0])
    assert db.run("stat -c %a /var/backups/shop").out == "700\n"
    assert orders(soko) == int(db.run(f"mysql -e 'CREATE DATABASE t' && zcat /var/backups/shop/{files[0]} | mysql t && "
                                      "mysql -N -e 'SELECT COUNT(*) FROM t.orders; DROP DATABASE t'", user="root").check().out)
    assert len(db.run("mysql -N -e 'SHOW DATABASES'", user="root").lines) == 5, "the practice copy should be gone"


def test_wish_5_only_the_front_door(soko, customer):
    for server, ports in (("lb-01", "80 443"), ("web-01", "8000"), ("web-02", "8000"), ("db-01", "3306"), ("mon-01", "9090")):
        for port in ports.split():
            reached = customer.run(f"nc -z -w 1 {server} {port}").code == 0
            assert reached == (server == "lb-01"), f"{server}:{port}"
        assert "Status: active" in soko[server].run("ufw status", user="root").out


def test_wish_6_somebody_watches(soko):
    mon = soko["mon-01"]
    ask = """curl -s --data-urlencode 'query=sum(up{job="shop"})' http://127.0.0.1:9090/api/v1/query | jq -r '.data.result[0].value[1]'"""
    assert mon.wait(f'[ "$({ask})" = 2 ]', 30), mon.run(ask).out
    assert "ShopDown" in mon.run("curl -s http://127.0.0.1:9090/api/v1/rules | jq -r '.data.groups[].rules[].name'").out


def test_wish_7_no_password_to_read(soko, target):
    env = soko["web-01"].run("cat /etc/duka/duka.env", user="root").check().out
    secrets = re.findall(r"^(?:DUKA_TOKEN|DUKA_DB_PASSWORD)=(\S+)$", env, re.M)
    texts = [f.read_text() for f in target.rglob("*") if f.is_file()]
    assert len(secrets) == 2 and not any(s in text for s in secrets for text in texts)
    assert not any("PRIVATE KEY-----\n" in text for text in texts)


def test_wish_8_one_command(soko, customer):
    before = orders(soko)
    again = customer.script("build.sh", timeout=400).check()
    changed = dict(re.findall(r"^(\S+)\s+: ok=\d+\s+changed=(\d+)", again.out, re.M))
    assert {changed[name] for name in SERVERS} == {"0"} and orders(soko) == before
    ruin = "systemctl disable --now duka; rm -rf /srv/duka /etc/duka /etc/systemd/system/duka.service; userdel duka"
    soko["web-02"].run(ruin, user="root")
    customer.script("build.sh", timeout=400).check()
    assert soko["lb-01"].wait("curl -sf http://web-02:8000/readyz", 20)


def test_wish_9_a_new_version_nobody_notices(soko, customer):
    ask = f"while true; do {WEB} -o /dev/null -w '%{{http_code}}\\n' https://soko.test/; sleep 0.05; done > /tmp/codes"
    customer.run("cat > /tmp/ask.sh; setsid bash /tmp/ask.sh > /dev/null 2>&1 &", stdin=ask).check()
    result = customer.script("update.sh", "2.0", timeout=300)
    codes = customer.run("pkill -f '^bash /tmp/ask'; cat /tmp/codes").lines
    result.check()
    assert len(codes) > 50 and set(codes) == {"200"}, f"{sum(c != '200' for c in codes)} of {len(codes)} customers saw an error"
    for _ in range(4):
        assert "Version 2.0" in customer.run(f"{WEB} https://soko.test/").out


def test_wish_10_the_runbook(target):
    text = (target / "RUNBOOK.md").read_text()
    parts = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", text, re.M | re.S))
    for name in ("The servers", "Is it well?", "Build a server again", "A new version", "Bring back a backup", "When it's down"):
        assert len(parts.get(name, "").split()) >= 10, f"'{name}' is missing or very short"
    assert "TODO" not in text and text.count("```bash") >= 4


def test_kata_tell_it(target):
    assert len((target / "kata.txt").read_text().split()) >= 60
