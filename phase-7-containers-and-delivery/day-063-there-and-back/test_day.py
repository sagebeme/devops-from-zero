"""Day 63: There and Back. Runs on your own computer, and removes what it made. The tests run in this order."""

import pytest
import yaml


@pytest.fixture(scope="module")
def shop(laptop, tmp_path_factory):
    """A copy of the folder, with an image name, a port and a project of its own."""
    folder = tmp_path_factory.mktemp("shop")
    laptop.run(f"cp -r --no-preserve=mode . {folder}/").check()
    laptop.folder = folder
    env = {"IMAGE": laptop.name + "-duka", "PORT": str(laptop.port), "COMPOSE_PROJECT_NAME": laptop.name}

    def run(command, timeout=200):
        return laptop.run(command, timeout=timeout, **env)
    yield run
    run("SHOP_VERSION=x docker compose down -v")


def version(shop):
    return shop('curl -s "http://127.0.0.1:$PORT/" | grep -o "Version [0-9.]*"').out.strip()


@pytest.fixture(scope="module")
def released(shop):
    """Two good versions, and 1.2.0, which never gets well."""
    shop("bash release.sh 1.0.0").check()
    shop("bash release.sh 1.1.0").check()
    shop("cp shop/duka.py keep && echo 'raise SystemExit(1)' >> shop/duka.py").check()
    shop("bash release.sh 1.2.0; mv keep shop/duka.py").check()
    shop('docker image inspect "$IMAGE:1.0.0" "$IMAGE:1.1.0" "$IMAGE:1.2.0"').check()


def test_a_version_is_made_once(shop, released):
    before = shop('docker images -q "$IMAGE:1.0.0"').out
    assert shop("bash release.sh 1.0.0").code != 0 and shop('docker images -q "$IMAGE:1.0.0"').out == before
    for bad in ("latest", "1.0", "v1.0.0", "1.0.0-new"):
        assert shop(f"bash release.sh {bad}").code != 0


def test_deploy(shop, released):
    shop("bash deploy.sh 1.0.0").check()
    assert version(shop) == "Version 1.0.0"
    shop("bash deploy.sh 1.1.0").check()
    assert version(shop) == "Version 1.1.0"
    assert [ln.split()[1:] for ln in shop("cat releases.log").lines] == [["1.0.0", "ok"], ["1.1.0", "ok"]]


def test_a_version_that_does_not_exist(shop, released):
    assert shop("bash deploy.sh 7.0.0").code != 0
    assert version(shop) == "Version 1.1.0"


def test_a_sick_version_goes_back_by_itself(shop, released):
    result = shop("bash deploy.sh 1.2.0")
    assert result.code == 1, result.err
    assert version(shop) == "Version 1.1.0"
    assert shop("tail -n 1 releases.log").out.split()[1:] == ["1.2.0", "failed"]


def test_rollback(shop, released):
    shop("bash rollback.sh").check()
    assert version(shop) == "Version 1.0.0"


def test_kata_tidy_the_shelf(shop, released):
    shop('for v in 1.9.0 1.10.0 1.11.0; do docker tag "$IMAGE:1.1.0" "$IMAGE:$v"; done').check()
    shop("bash kata.sh").check()
    left = shop("docker images \"$IMAGE\" --format '{{.Tag}}' | sort -V").lines
    assert left == ["1.0.0", "1.9.0", "1.10.0", "1.11.0"]


def test_the_workflow(laptop, target):
    path = target / ".github/workflows/release.yml"
    lint = laptop.run(f"docker run --rm -i rhysd/actionlint:1.7.12 - < {path}")
    assert lint.code == 0, lint.out
    flow = yaml.safe_load(path.read_text())
    assert flow[True] == {"push": {"tags": ["v*"]}} and flow["permissions"] == {"contents": "read", "packages": "write"}
    text = path.read_text()
    assert "ghcr.io" in text and "secrets.GITHUB_TOKEN" in text and "push: true" in text
