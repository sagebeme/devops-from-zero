"""Day 62: A Robot That Checks. Runs on your own computer, in a container like the robot's. Needs internet."""

import pytest
import yaml

RIGHT = "row[0] * quantity"
BREAKS = {
    "the total is price plus quantity": (RIGHT, "row[0] + quantity"),
    "a quantity of 0 is accepted": ("quantity < 1", "quantity < 0"),
    "an unknown product isn't a 404": ('jsonify(error="no such product"), 404', 'jsonify(error="no such product"), 200'),
    "orders can be read without a token": ("if not token or not hmac.compare_digest(given.encode(), token.encode()):", "if not token:"),
}


@pytest.fixture(scope="module")
def robot(laptop, tmp_path_factory):
    """robot(old, new): run ci.sh on a copy of the folder, with `old` replaced by `new` in duka.py."""
    image = laptop.name + "-robot:1"
    recipe = "FROM python:3.14-slim\nCOPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\n"
    laptop.run(f"docker build -q -t {image} -f - .", stdin=recipe, timeout=300).check()

    def run(old=RIGHT, new=RIGHT):
        folder = tmp_path_factory.mktemp("repo")
        laptop.run(f"cp -r --no-preserve=mode . {folder}/").check()
        text = (folder / "duka.py").read_text()
        assert old in text
        (folder / "duka.py").write_text(text.replace(old, new))
        return laptop.run(f"docker run --rm --user $(id -u) -e PYTHONDONTWRITEBYTECODE=1 -v {folder}:/repo -w /repo {image} bash ci.sh")
    return run


def test_the_right_shop_is_green(robot):
    result = robot()
    assert result.code == 0 and " passed" in result.out, result.out + result.err


@pytest.mark.parametrize("name", BREAKS)
def test_a_broken_shop_is_red(robot, name):
    assert " passed" in robot().out
    assert robot(*BREAKS[name]).code != 0, f"your tests didn't notice that {name}"


def test_the_linter_counts_too(robot):
    assert " passed" in robot().out
    assert robot("import hmac", "import hmac\nimport this_is_unused").code != 0


def test_the_workflow(laptop, target):
    path = target / ".github/workflows/test.yml"
    lint = laptop.run(f"docker run --rm -i rhysd/actionlint:1.7.12 - < {path}")
    assert lint.code == 0, lint.out
    flow = yaml.safe_load(path.read_text())
    assert set(flow[True]) >= {"push", "pull_request"}  # YAML reads the word "on" as True
    assert flow["permissions"] == {"contents": "read"}
    job = next(iter(flow["jobs"].values()))
    assert job["timeout-minutes"] <= 10
    assert any("ci.sh" in step.get("run", "") for step in job["steps"])
    assert laptop.run("bash kata.sh .").code == 0 or "uses" not in path.read_text()


def test_kata_pinned(laptop, tmp_path):
    flows = tmp_path / ".github/workflows"
    flows.mkdir(parents=True)
    number = "a" * 40
    (flows / "a.yml").write_text(f"steps:\n  - uses: x/good@{number} # v1\n  - uses: x/loose@v4\n  - uses: ./local\n  # uses: old/one@v1\n")
    result = laptop.run(f"bash kata.sh {tmp_path}")
    assert (result.lines, result.code) == (["a.yml:3: x/loose@v4"], 1)
    (flows / "a.yml").write_text(f"steps:\n  - uses: x/good@{number}\n")
    (flows / "b.yaml").write_text("steps:\n  - name: hi\n    uses: 'y/main@main'\n")
    result = laptop.run(f"bash kata.sh {tmp_path}")
    assert (result.lines, result.code) == (["b.yaml:3: y/main@main"], 1)
