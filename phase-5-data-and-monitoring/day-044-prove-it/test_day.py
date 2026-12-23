"""Day 44: Prove It."""

import pytest


@pytest.fixture
def db(server):
    server.run("mysql < /dev/stdin", user="root", stdin="""
        DROP DATABASE IF EXISTS duka_check; DROP DATABASE IF EXISTS copy; DROP DATABASE duka; CREATE DATABASE duka; USE duka;
        SOURCE /shop/schema.sql; INSERT INTO orders VALUES (1, 1, 2), (2, 3, 10), (3, 1, 4), (4, 5, 1);""").check()
    return server


def sql(db, query):
    return db.run(f'mysql -N -e "{query}"', user="root").check().out


def backup(db):
    path = db.script("backup-db.sh", user="root").check().lines[-1]
    assert path.startswith("/var/backups/duka-db/duka-20") and path.endswith(".sql.gz")
    return path


def test_backup_and_restore_next_door(db):
    path = backup(db)
    assert db.run("stat -c %a /var/backups/duka-db", user="root").out == "700\n"
    db.script("restore-db.sh", path, "copy", user="root").check()
    assert sql(db, "SELECT * FROM copy.orders") == sql(db, "SELECT * FROM duka.orders")
    sql(db, "DELETE FROM copy.orders")
    assert db.script("restore-db.sh", path, "copy", user="root").code != 0, "it should refuse a database that exists"
    assert sql(db, "SELECT COUNT(*) FROM copy.orders") == "0\n"


def test_a_failed_dump_leaves_nothing(db):
    db.run("rm -rf /var/backups/duka-db; systemctl stop mysql", user="root").check()
    try:
        assert db.script("backup-db.sh", user="root").code != 0
        assert db.run("ls /var/backups/duka-db 2> /dev/null", user="root").out == ""
    finally:
        db.run("systemctl start mysql", user="root").check()


def test_check_backup(db):
    path = backup(db)
    assert db.script("check-backup.sh", path, user="root").check().lines == ["orders 4", "products 5"]
    db.run(f"zcat {path} | head -n 30 | gzip > /tmp/half.sql.gz; echo 'garbage;' | gzip > /tmp/bad.sql.gz", user="root").check()
    for bad in ("/tmp/half.sql.gz", "/tmp/bad.sql.gz", "/tmp/none.gz"):
        assert db.script("check-backup.sh", bad, user="root").code != 0
        assert "duka_check" not in sql(db, "SHOW DATABASES")
    assert sql(db, "SELECT COUNT(*) FROM duka.orders") == "4\n"


def test_kata_1640(db):
    path = backup(db)
    sql(db, "DELETE FROM duka.orders WHERE id IN (1, 2, 4); INSERT INTO duka.orders VALUES (5, 2, 7)")
    db.script("kata.sh", path, user="root").check()
    assert sql(db, "SELECT * FROM duka.orders ORDER BY id") == "1\t1\t2\n2\t3\t10\n3\t1\t4\n4\t5\t1\n5\t2\t7\n"
