"""Starts, uses and removes the practice servers. The ./lab command and the tests both use this file.

A day says which servers it needs in its lab.env file:

    SERVERS="web-01 web-02"    their names; one Docker container each
    IMAGE=server               server, data (adds MySQL), monitor (adds Prometheus, Grafana)
                               or control (adds Ansible, Puppet, OpenTofu)
    DATA="db-01"               servers in the list that use the data image instead (optional)
    MONITOR="mon-01"           the same, for the monitor image
    CONTROL="control-01"       the same, for the control image
    SSH_KEY="id_ed25519"       make this SSH key for Amina on the first server, and let it into the others (optional)
    ALIASES="web-01=shop.duka.test"    extra names the lab's DNS gives a server (optional)

Each server sees these folders from your laptop, and can't change them:

    /work   the day's starter/ (or solution/) folder
    /day    the whole day folder
    /shop   Duka Letu's code

If the day has a setup.sh, it runs in every server, as root, before you get it.
"""

from __future__ import annotations

import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABEL = "devops-from-zero"

# What a server needs to run systemd and a firewall. This is much less than Docker's --privileged,
# which would let the server reach the real laptop.
FLAGS = [
    "--cap-add", "NET_ADMIN", "--cap-add", "SYS_PTRACE", "--tmpfs", "/run", "--tmpfs", "/run/lock",
    "--dns-search", ".", "--cgroupns", "private", "--security-opt", "writable-cgroups=true", "--memory", "600m", "--pids-limit", "800",
]


class LabError(Exception):
    """The lab couldn't do what was asked; the message says why, in plain words."""


@dataclass
class Result:
    """What a command printed, what it complained about, and its exit code."""

    out: str
    err: str
    code: int

    def check(self) -> Result:
        """Return this result, or raise AssertionError showing the output if the command failed."""
        assert self.code == 0, f"exit code {self.code}\n--- output ---\n{self.out}\n--- errors ---\n{self.err}"
        return self

    @property
    def lines(self) -> list[str]:
        """The output, one item per line, without the empty line at the end."""
        return self.out.rstrip("\n").split("\n") if self.out.strip() else []


def docker(*args: str, stdin: str | None = None, timeout: float = 120) -> Result:
    """Run a docker command and return what happened. Raises LabError if Docker isn't installed or hangs."""
    try:
        p = subprocess.run(["docker", *args], input=stdin, capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError:
        raise LabError("Docker isn't installed. See 'Setting up' in README.md.") from None
    except subprocess.TimeoutExpired:
        raise LabError(f"docker {args[0]} took longer than {timeout:.0f} seconds.") from None
    return Result(p.stdout, p.stderr, p.returncode)


def find_day(number: int) -> Path:
    """The folder of day `number`. Raises LabError if there is no such day."""
    found = sorted(ROOT.glob(f"phase-*/day-{number:03d}-*"))
    if not found:
        raise LabError(f"There is no Day {number}.")
    return found[0]


def read_env(day: Path) -> dict[str, str]:
    """The settings in the day's lab.env, or one ordinary server called web-01 if it has none."""
    settings = {"SERVERS": "web-01", "IMAGE": "server", "DATA": "", "MONITOR": "", "CONTROL": "", "SSH_KEY": "", "ALIASES": ""}
    path = day / "lab.env"
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.startswith("#"):
                key, value = line.split("=", 1)
                settings[key.strip()] = value.strip().strip('"')
    return settings


def ensure_image(kind: str) -> str:
    """The Docker image for a kind of server, built first if it's missing (a few minutes, once)."""
    name = f"devops-lab-{kind}"
    if docker("image", "inspect", name).code != 0:
        print(f"Building the {kind} image. This happens once and takes a few minutes...", flush=True)
        code = subprocess.run(["docker", "build", "--target", kind, "-t", name, str(ROOT / "image")]).returncode
        if code != 0:
            raise LabError("The image didn't build. The message above says why.")
    return name


@dataclass
class Server:
    """One practice server."""

    name: str
    container: str

    def run(self, command: str, user: str = "amina", timeout: float = 60, stdin: str | None = None) -> Result:
        """Run a line of Bash in the server, from the user's home folder."""
        home = "/root" if user == "root" else f"/home/{user}"
        args = ["exec", *(["-i"] if stdin is not None else []), "-u", user, "-w", home, "-e", f"HOME={home}",
                "-e", f"USER={user}", self.container, "bash", "-c", command]
        return docker(*args, stdin=stdin, timeout=timeout)

    def script(self, name: str, *args: str, user: str = "amina", timeout: float = 60, stdin: str | None = None) -> Result:
        """Run one of the day's files: `bash /work/NAME ARGS...`."""
        quoted = " ".join("'" + a.replace("'", "'\\''") + "'" for a in args)
        return self.run(f"bash '/work/{name}' {quoted}", user=user, timeout=timeout, stdin=stdin)

    def wait(self, command: str, seconds: float = 15, user: str = "root") -> bool:
        """Try `command` until it succeeds; False if it never does within `seconds`."""
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            if self.run(command, user=user).code == 0:
                return True
            time.sleep(0.3)
        return False

    @property
    def ip(self) -> str:
        """The server's address, which your laptop can reach too."""
        return docker("inspect", "-f", "{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}", self.container).out.strip()


def start(day: Path, work: Path, prefix: str, booted: bool = True) -> dict[str, Server]:
    """Start the day's servers, run its setup.sh in each, and return them by name.

    `prefix` keeps labs apart: your own lab uses "duka", each test uses its own. With booted=False the
    servers skip systemd, which is quicker but means no services. Raises LabError if one doesn't start.
    """
    settings = read_env(day)
    names = settings["SERVERS"].split()
    kinds = {name: kind.lower() for kind in ("DATA", "MONITOR", "CONTROL") for name in settings[kind].split()}
    images = {n: ensure_image(kinds.get(n, settings["IMAGE"])) for n in names}
    net = f"{prefix}-net"
    made = docker("network", "create", "--label", LABEL, "--label", f"{LABEL}.lab={prefix}", net)
    if made.code != 0:
        raise LabError(f"Docker couldn't make the lab's network: {made.err.strip()}")
    aliases = [pair.split("=") for pair in settings["ALIASES"].split()]
    servers = {}
    for name in names:
        container = f"{prefix}-{name}"
        args = ["run", "-d", "--name", container, "--hostname", name, "--network", net, "--network-alias", name,
                *[part for owner, alias in aliases if owner == name for part in ("--network-alias", alias)],
                "--label", LABEL, "--label", f"{LABEL}.lab={prefix}", *FLAGS,
                "-v", f"{work}:/work:ro", "-v", f"{day}:/day:ro", "-v", f"{ROOT / 'shop'}:/shop:ro", images[name]]
        started = docker(*args[:1], *([] if booted else ["--init"]), *args[1:], *([] if booted else ["sleep", "infinity"]))
        if started.code != 0:
            stop(prefix)
            raise LabError(f"{name} didn't start: {started.err.strip()}")
        servers[name] = Server(name, container)
    if settings["SSH_KEY"]:
        share_key(settings["SSH_KEY"], list(servers.values()))
    for server in servers.values():
        if booted and not server.wait("systemctl is-system-running 2>&1 | grep -qE 'running|degraded'", 40):
            stop(prefix)
            raise LabError(f"{server.name} started but isn't ready. Try: ./lab stop, then start again.")
        if (day / "setup.sh").is_file():
            done = server.run("bash /day/setup.sh", user="root", timeout=180)
            if done.code != 0:
                stop(prefix)
                raise LabError(f"setup.sh failed in {server.name}:\n{done.out}{done.err}")
    return servers


def share_key(name: str, servers: list[Server]) -> None:
    """Make an SSH key pair for Amina on the first server, and add its public half to the others."""
    made = f"mkdir -p -m 700 .ssh && ssh-keygen -q -t ed25519 -N '' -C amina@practice-key -f .ssh/{name} && cat .ssh/{name}.pub"
    public = servers[0].run(made).check().out
    for server in servers[1:]:
        server.run("mkdir -p -m 700 .ssh && cat >> .ssh/authorized_keys && chmod 600 .ssh/authorized_keys", stdin=public).check()


def running(prefix: str) -> dict[str, Server]:
    """The servers of a lab that is already up, by name."""
    names = docker("ps", "--filter", f"label={LABEL}.lab={prefix}", "--format", "{{.Names}}").lines
    return {n.removeprefix(f"{prefix}-"): Server(n.removeprefix(f"{prefix}-"), n) for n in sorted(names)}


def stop(prefix: str) -> int:
    """Remove a lab's servers and network. Returns how many servers were removed. Touches nothing else."""
    ids = docker("ps", "-aq", "--filter", f"label={LABEL}.lab={prefix}").lines
    if ids:
        docker("rm", "-f", "-v", *ids)
    nets = docker("network", "ls", "-q", "--filter", f"label={LABEL}.lab={prefix}").lines
    if nets:
        docker("network", "rm", *nets)
    return len(ids)
