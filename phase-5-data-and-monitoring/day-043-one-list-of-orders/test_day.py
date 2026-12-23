"""Day 43: One List of Orders."""

import re

import pytest

PASSWORD = "3f9a0c"  # made up for the test's own server


@pytest.fixture(scope="module")
def shop(servers):
    db, web = servers["db-01"], servers["web-01"]
    for _ in range(2):
        db.run(f"DUKA_DB_PASSWORD={PASSWORD} bash /work/1-setup-db.sh {web.ip}", timeout=120).check()
    web.run(f"DUKA_DB_PASSWORD={PASSWORD} bash /work/2-connect.sh {db.ip}").check()
    assert web.wait("curl -sf http://localhost:8000/readyz", 15), web.run("journalctl -u duka -n 20 --no-pager", user="root").out
    return servers


def client(shop, sql, extra=""):
    code = (f"import pymysql; c = pymysql.connect(host='{shop['db-01'].ip}', user='duka', password='{PASSWORD}', database='duka', "
            f"autocommit=True{extra}).cursor(); c.execute({sql!r}); print(c.fetchall())")
    return shop["web-01"].run("python3 -", stdin=code)


TLS = ", ssl={'check_hostname': False, 'verify_mode': False}"


def test_an_order_lands_in_the_database(shop):
    out = shop["web-01"].run("""curl -s --json '{"product_id": 2, "quantity": 3}' http://localhost:8000/api/orders""").check().out
    assert '"total_kes":450' in out
    assert shop["db-01"].run("mysql -N -e 'SELECT product_id, quantity FROM duka.orders'", user="root").check().out == "2\t3\n"


def test_the_shop_can_do_its_job_and_no_more(shop):
    client(shop, "SELECT COUNT(*) FROM products", TLS).check()
    for sql in ("UPDATE products SET price_kes = 1", "DELETE FROM orders", "DROP TABLE orders", "SELECT * FROM mysql.user"):
        assert "denied" in client(shop, sql, TLS).err, f"the shop's user can run: {sql}"
    grants = shop["db-01"].run(f"mysql -N -e \"SHOW GRANTS FOR 'duka'@'{shop['web-01'].ip}'\"", user="root").check().out
    assert "ALL PRIVILEGES" not in grants


def test_no_encryption_no_entry(shop):
    refused = client(shop, "SELECT 1", ", ssl_disabled=True")
    assert refused.code != 0 and "insecure transport" in refused.err


def test_the_firewall_and_the_secret(shop):
    db = shop["db-01"]
    rules = db.run("ufw status", user="root").check().out
    assert "Status: active" in rules
    assert re.search(rf"^3306/tcp\s+ALLOW\s+{re.escape(shop['web-01'].ip)}\s*$", rules, re.M)
    assert not re.search(r"^3306\S*\s+ALLOW\s+Anywhere", rules, re.M)
    assert db.run("systemctl is-enabled mysql").out == "enabled\n"
    assert shop["web-01"].run("stat -c %a /etc/duka/duka.env", user="root").out == "600\n"


def test_kata_read_only_rehema(shop):
    db = shop["db-01"]
    db.run("useradd rehema; mysql < /work/kata.sql && mysql < /work/kata.sql", user="root").check()
    ask = "sudo -u rehema mysql -N -e"
    db.run(f"{ask} 'SELECT COUNT(*) FROM duka.orders; SELECT COUNT(*) FROM duka.products'", user="root").check()
    assert db.run(f"{ask} 'DELETE FROM duka.orders'", user="root").code != 0
    assert db.run(f"{ask} 'SELECT user FROM mysql.user'", user="root").code != 0
