"""What every day's tests share.

    target   the folder being tested: the day's starter/ (yours), or solution/ when LAB_TARGET=solution
    box      one quick server, new for every test, with no services running
    servers  the day's servers, started like real ones and shared by all the day's tests
    server   the first of them
    fresh    the day's servers, new for every test, for tests that break things

Everything is removed afterwards. If Docker isn't running the tests are skipped with a hint, unless
LAB_REQUIRE=1 (tools/verify.py sets it), which makes that a failure so nothing passes by being skipped.
"""

from __future__ import annotations

import json
import os
import re
import sys
import uuid
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent / "tools"))

import labkit  # noqa: E402


def pytest_configure(config):
    config.addinivalue_line("markers", "passes_on_starter: this test may pass before you've written anything")


@pytest.fixture(scope="module")
def day(request) -> Path:
    """The day's folder."""
    return Path(request.path).parent


@pytest.fixture(scope="module")
def target(day) -> Path:
    """The folder whose files are tested."""
    which = os.environ.get("LAB_TARGET", "starter")
    if which not in ("starter", "solution"):
        raise pytest.UsageError("LAB_TARGET must be 'starter' or 'solution'")
    return day / which


def _lab(day: Path, target: Path, booted: bool):
    prefix = f"dt-{uuid.uuid4().hex[:8]}"
    try:
        yield labkit.start(day, target, prefix, booted)
    except labkit.LabError as error:
        if os.environ.get("LAB_REQUIRE") == "1":
            pytest.fail(str(error))
        pytest.skip(str(error))
    finally:
        labkit.stop(prefix)


@pytest.fixture
def box(day, target):
    for servers in _lab(day, target, booted=False):
        yield next(iter(servers.values()))


@pytest.fixture(scope="module")
def servers(day, target):
    yield from _lab(day, target, booted=True)


@pytest.fixture
def server(servers):
    return next(iter(servers.values()))


@pytest.fixture
def fresh(day, target):
    yield from _lab(day, target, booted=True)


@pytest.fixture(scope="session")
def play():
    """play(server, "site.yml", "--check"): run a playbook with Ansible. Returns the Result, and per host how much it changed."""
    def run(server, *args):
        result = server.run("play " + " ".join(args), timeout=240)
        recap = re.findall(r"^(\S+)\s+: ok=\d+\s+changed=(\d+)\s+unreachable=(\d+)\s+failed=(\d+)", result.out, re.M)
        return result, {host: int(changed) for host, changed, *_ in recap}
    return run


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Write each test's outcome to the file named by LAB_REPORT, for tools/verify.py."""
    report = (yield).get_result()
    path = os.environ.get("LAB_REPORT")
    if path and (report.when == "call" or report.outcome != "passed"):
        entry = {"nodeid": item.nodeid, "outcome": report.outcome, "when": report.when,
                 "passes_on_starter": item.get_closest_marker("passes_on_starter") is not None}
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
