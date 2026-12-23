"""What every day's tests share.

    target   the folder being tested: the day's starter/ (yours), or solution/ when LAB_TARGET=solution
    box      one quick server, new for every test, with no services running
    servers  the day's servers, started like real ones and shared by all the day's tests
    server   the first of them
    fresh    the day's servers, new for every test, for tests that break things
    play     runs an Ansible playbook on the control server
    laptop   your own computer, for the days about Docker
    cluster  the same, with kubectl and a Kubernetes cluster

Everything is removed afterwards. If Docker isn't running the tests are skipped with a hint, unless
LAB_REQUIRE=1 (tools/verify.py sets it), which makes that a failure so nothing passes by being skipped.
"""

from __future__ import annotations

import fcntl
import json
import os
import re
import socket
import subprocess
import sys
import time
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


class Laptop:
    """Your own computer, for the days about Docker. `name` is unique: containers, volumes, networks and images whose names
    start with it are removed after the tests."""

    def __init__(self, folder: Path):
        self.name = f"dt-{uuid.uuid4().hex[:8]}"
        self.folder = folder
        self.env: dict[str, str] = {}
        with socket.socket() as free:
            free.bind(("127.0.0.1", 0))
            self.port = free.getsockname()[1]

    def run(self, command: str, timeout: float = 120, stdin: str | None = None, **env: str) -> labkit.Result:
        """Run a line of Bash in the folder."""
        try:
            p = subprocess.run(["bash", "-c", command], cwd=self.folder, input=stdin, capture_output=True, text=True,
                               timeout=timeout, env={**os.environ, **self.env, **env})
        except subprocess.TimeoutExpired:
            pytest.fail(f"took longer than {timeout:.0f} seconds: {command}")
        return labkit.Result(p.stdout, p.stderr, p.returncode)

    def wait(self, command: str, seconds: float = 30) -> bool:
        """Try `command` until it succeeds; False if it never does within `seconds`."""
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            if self.run(command).code == 0:
                return True
            time.sleep(0.3)
        return False

    def clean(self):
        for kind, listing in (("container", "ps -a --format '{{.Names}}'"), ("volume", "volume ls -q"),
                              ("network", "network ls --format '{{.Name}}'"), ("image", "images --format '{{.Repository}}:{{.Tag}}'")):
            for name in self.run(f"docker {listing}").lines:
                if name.startswith(self.name):
                    self.run(f"docker {kind} rm -f {'-v ' if kind == 'container' else ''}'{name}'")


@pytest.fixture(scope="module")
def laptop(target):
    """Your own computer, with Docker. Commands run in the folder that's being tested."""
    computer = Laptop(target)
    if computer.run("docker version").code != 0:
        (pytest.fail if os.environ.get("LAB_REQUIRE") == "1" else pytest.skip)("Docker isn't running.")
    yield computer
    computer.clean()


KUBE = {"KUBE_CLUSTER": "duka-test"}
TOOLS = Path(__file__).parent / ".tools"


@pytest.fixture(scope="module")
def cluster(laptop, tmp_path_factory):
    """Your computer, with kubectl pointed at an empty namespace of a test cluster. The cluster is started if it isn't running."""
    TOOLS.mkdir(exist_ok=True)
    with open(TOOLS / "lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        started = laptop.run(f"bash '{TOOLS.parent}/kube' start", timeout=900, **KUBE)
        assert started.code == 0, started.out + started.err
    config = tmp_path_factory.mktemp("kube") / "config"
    config.write_text((TOOLS / "duka-test.kubeconfig").read_text())
    config.chmod(0o600)
    laptop.env = {"KUBECONFIG": str(config), "PATH": f"{TOOLS}:{os.environ['PATH']}"}
    laptop.run(f"kubectl create namespace {laptop.name} && kubectl config set-context --current --namespace {laptop.name}").check()
    yield laptop
    laptop.run(f"kubectl delete namespace {laptop.name} --wait=false")
    laptop.env = {}


def pytest_sessionfinish(session):
    """Delete the test cluster at the very end, if there is one."""
    if not hasattr(session.config, "workerinput") and (TOOLS / "duka-test.kubeconfig").exists() and not os.environ.get("LAB_KEEP"):
        subprocess.run(["bash", str(TOOLS.parent / "kube"), "stop"], env={**os.environ, **KUBE}, capture_output=True)
        (TOOLS / "duka-test.kubeconfig").unlink(missing_ok=True)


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
