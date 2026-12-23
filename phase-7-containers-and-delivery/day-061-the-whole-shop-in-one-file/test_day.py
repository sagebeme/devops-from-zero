"""Day 61: The Whole Shop in One File. Runs on your own computer, and removes what it made. Needs internet."""

import pytest

ORDER = """curl -s --json '{"product_id": 1, "quantity": 2}'"""


@pytest.fixture(scope="module")
def shop(laptop, tmp_path_factory):
    """The shop, started from a copy of the folder with passwords of its own."""
    folder = tmp_path_factory.mktemp("shop")
    laptop.run(f"cp -r --no-preserve=mode . {folder}/").check()
    laptop.folder = folder
    (folder / ".env").write_text(f"DB_PASSWORD=test-only-1\nMYSQL_ROOT_PASSWORD=test-only-2\nPORT={laptop.port}\n"
                                 f"COMPOSE_PROJECT_NAME={laptop.name}\n")
    up = laptop.run("docker compose up -d --build --wait", timeout=580)
    yield laptop if up.code == 0 else up
    laptop.run("docker compose down -v --rmi local")


@pytest.fixture
def running(shop, laptop):
    assert shop is laptop, shop.err[-2000:]
    return f"http://127.0.0.1:{laptop.port}"


def test_the_shop_is_open_and_remembers(laptop, running):
    assert "Unga 2kg" in laptop.run(f"curl -s {running}/").out
    assert '"id":1' in laptop.run(f"{ORDER} {running}/api/orders").out
    laptop.run("docker compose down && docker compose up -d --wait", timeout=200).check()
    assert '"id":2' in laptop.run(f"{ORDER} {running}/api/orders").out, "the first order is gone"


def test_walls(laptop, running):
    assert laptop.run("docker compose exec -T door nc -z -w 2 shop 8000").code == 0
    assert laptop.run("docker compose exec -T door nc -z -w 2 db 3306").code != 0, "the door can reach the database"
    ports = laptop.run("docker compose ps --format '{{.Service}} {{.Ports}}'").out
    assert ports.count("->") == 1 and f"127.0.0.1:{laptop.port}->80" in ports


def test_least_privilege(laptop, running):
    ask = """docker compose exec -T db sh -c 'mysql -uduka -p"$DB_PASSWORD" duka -N -e "SHOW GRANTS"'"""
    grants = laptop.run(ask).check().out
    assert "ALL PRIVILEGES" not in grants and "INSERT" in grants and "DELETE" not in grants


def test_a_missing_password_stops_it(laptop, shop):
    result = laptop.run("docker compose --env-file /dev/null config")
    assert result.code != 0 and "PASSWORD" in result.err


def test_every_service_comes_back(laptop, running):
    names = laptop.run("docker compose ps -q").lines
    policy = laptop.run(f"docker inspect -f '{{{{.HostConfig.RestartPolicy.Name}}}}' {' '.join(names)}").lines
    assert policy == ["unless-stopped"] * 3


def test_kata_take_the_orders_home(laptop, running):
    laptop.run("bash kata.sh home.sql").check()
    dump = (laptop.folder / "home.sql").read_text()
    assert "INSERT INTO `orders`" in dump and "Dump completed" in dump and "test-only" not in (laptop.folder / "kata.sh").read_text()
    laptop.run("docker compose stop db").check()
    failed = laptop.run("bash kata.sh again.sql")
    assert failed.code != 0 and not (laptop.folder / "again.sql").exists()
