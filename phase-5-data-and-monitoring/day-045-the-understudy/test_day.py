"""Day 45: The Understudy."""

import pytest

PASSWORD = "c0ffee77"  # made up for the test's own servers


@pytest.fixture(scope="module")
def pair(servers):
    source, replica = servers["db-01"], servers["db-02"]
    source.run(f"COPIER_PASSWORD={PASSWORD} bash /work/1-make-source.sh {replica.ip}").check()
    replica.run(f"COPIER_PASSWORD={PASSWORD} bash /work/2-make-replica.sh {source.ip}", timeout=120).check()
    return source, replica


def sql(server, query):
    return server.run(f'mysql -N -e "{query}"', user="root")


def rows(server):
    return sql(server, "SELECT COUNT(*) FROM duka.orders").out.strip()


def test_old_and_new_orders_arrive(pair):
    source, replica = pair
    assert rows(replica) == rows(source) != ""
    before = int(rows(source))
    sql(source, "INSERT INTO duka.orders (product_id, quantity) VALUES (5, 9)").check()
    assert replica.wait(f"test $(mysql -N -e 'SELECT COUNT(*) FROM duka.orders') = {before + 1}", 10)


def test_the_replica_refuses_changes(pair):
    result = sql(pair[1], "DELETE FROM duka.orders")
    assert result.code != 0 and "read-only" in result.err


def test_the_copier_can_only_copy(pair):
    grants = sql(pair[0], f"SHOW GRANTS FOR 'copier'@'{pair[1].ip}'").check().lines
    assert grants == [f"GRANT REPLICATION SLAVE ON *.* TO `copier`@`{pair[1].ip}`"]


def test_is_it_copying(pair):
    replica = pair[1]
    assert replica.script("3-is_it_copying.sh").check().out == "ok\n"
    sql(replica, "STOP REPLICA SQL_THREAD").check()
    broken = replica.script("3-is_it_copying.sh")
    assert (broken.out, broken.code) == ("broken\n", 1)
    sql(replica, "START REPLICA").check()
    assert replica.wait("bash /work/3-is_it_copying.sh", 10, user="amina")


def test_kata_the_lead_is_ill(pair):
    source, replica = pair
    source.run("systemctl stop mysql", user="root").check()
    replica.script("kata.sh").check()
    replica.run("systemctl restart mysql", user="root").check()
    before = int(rows(replica))
    sql(replica, "INSERT INTO duka.orders (product_id, quantity) VALUES (1, 1)").check()
    assert int(rows(replica)) == before + 1
    assert sql(replica, "SHOW REPLICA STATUS").out == ""
