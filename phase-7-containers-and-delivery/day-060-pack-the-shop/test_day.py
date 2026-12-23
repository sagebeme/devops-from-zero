"""Day 60: Pack the Shop. Runs on your own computer, and removes what it made. Needs internet."""

import re
import time

import pytest

HADOLINT = "docker run --rm -i hadolint/hadolint:v2.17.0-alpine hadolint -"


@pytest.fixture(scope="module")
def image(laptop, tmp_path_factory):
    """The image, built from a copy of the folder that also has a secret in .env."""
    folder = tmp_path_factory.mktemp("build")
    laptop.run(f"cp -r --no-preserve=mode . {folder}/ && echo 'DUKA_TOKEN=do-not-pack-me' > {folder}/.env").check()
    name = laptop.name + "-duka:1.0"
    laptop.run(f"docker build -t {name} --build-arg VERSION=1.0 {folder}", timeout=300).check()
    return name


@pytest.fixture(scope="module")
def running(laptop, image):
    name = laptop.name + "-shop"
    laptop.run(f"docker run -d --name {name} -p 127.0.0.1:{laptop.port}:8000 {image}").check()
    assert laptop.wait(f"curl -sf http://127.0.0.1:{laptop.port}/readyz"), laptop.run(f"docker logs {name}").err
    return name


def test_the_shop_runs_and_takes_orders(laptop, running):
    assert "Version 1.0" in laptop.run(f"curl -s http://127.0.0.1:{laptop.port}/").out
    order = """curl -s --json '{"product_id": 1, "quantity": 2}'"""
    assert '"total_kes":320' in laptop.run(f"{order} http://127.0.0.1:{laptop.port}/api/orders").out


def test_not_root_and_healthy(laptop, running):
    assert laptop.run(f"docker exec {running} python -c 'import getpass; print(getpass.getuser())'").check().out == "duka\n"
    assert laptop.wait(f"[ $(docker inspect -f '{{{{.State.Health.Status}}}}' {running}) = healthy ]")


def test_no_secret_inside(laptop, image):
    found = laptop.run(f"docker run --rm --entrypoint grep {image} -rl do-not-pack-me /app /data")
    assert found.out == "" and found.code == 1


def test_the_order_of_layers(target):
    text = (target / "Dockerfile").read_text()
    steps = [text.find(s) for s in ("requirements.txt", "pip install", "duka.py", "\nUSER", "\nCMD [")]
    assert -1 not in steps and steps == sorted(steps), "libraries first, then your code, then USER and CMD"


@pytest.mark.parametrize("name", ["Dockerfile", "kata/Dockerfile"])
def test_hadolint(laptop, name):
    assert "FROM" in laptop.run(f"cat {name}").out
    result = laptop.run(f"{HADOLINT} < {name}", timeout=200)
    assert result.code == 0, result.out + result.err


def test_it_stops_quickly(laptop, running):
    start = time.monotonic()
    laptop.run(f"docker stop {running}").check()
    assert time.monotonic() - start < 8, "the program didn't hear the stop signal: use CMD with brackets"


def test_kata_leave_the_tools_at_home(laptop):
    name = laptop.name + "-prices:1"
    laptop.run(f"docker build -t {name} kata", timeout=300).check()
    page = laptop.run(f"docker run --rm {name} cat /usr/share/nginx/html/index.html").check().out
    assert re.findall(r"KES (\d+)", page) == ["160", "150", "60"]
    assert laptop.run(f"docker run --rm {name} sh -c 'command -v python3 python'").out == ""
