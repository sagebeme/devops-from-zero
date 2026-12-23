#!/usr/bin/env python3
"""Proves the course works. For every day (or only the days you name):

1. the folder has README.md, test_day.py, and starter/ and solution/ holding the same file names, and the
   README has every section;
2. every shell script in solution/ passes ShellCheck, and nothing in the day has Windows line endings;
3. every test passes against solution/, with nothing skipped;
4. every test fails against the untouched starter/, so the tests really check the work
   (a test marked @pytest.mark.passes_on_starter is allowed to pass).

    python3 tools/verify.py            # every day
    python3 tools/verify.py 1 2 14     # just those days
    python3 tools/verify.py 1-12       # a range

Needs Docker. Exits with 1 if anything is wrong.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {"__pycache__", ".pytest_cache", ".ruff_cache"}
HEADINGS = ("## The brief", "## What you'll use", "## Steps", "## The kata", "## When you're stuck", "## Sources")


def chosen_days(args: list[str]) -> list[Path]:
    """The day folders `args` ask for ("4", "1-12"), or all of them when there are no arguments."""
    numbers: set[int] = set()
    for arg in args:
        first, _, last = arg.partition("-")
        numbers.update(range(int(first), int(last or first) + 1))
    folders = sorted(ROOT.glob("phase-*/day-*"), key=lambda p: p.name)
    return [f for f in folders if not numbers or int(f.name.split("-")[1]) in numbers]


def files_in(folder: Path) -> set[str]:
    """Every file under `folder`, relative to it, leaving out caches."""
    return {str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_file() and not set(p.parts) & IGNORED}


def check_files(day: Path) -> list[str]:
    """What's wrong with a day's files, without running them. An empty list means they're fine."""
    missing = [n for n in ("README.md", "test_day.py", "starter", "solution") if not (day / n).exists()]
    if missing:
        return [f"missing {n}" for n in missing]
    problems = []
    starter, solution = files_in(day / "starter"), files_in(day / "solution")
    if starter != solution:
        problems.append(f"starter/ and solution/ hold different files: {sorted(starter ^ solution)}")
    readme = (day / "README.md").read_text(encoding="utf-8")
    problems += [f"README.md has no '{h}' section" for h in HEADINGS if h not in readme]
    problems += [f"Windows line endings: {f}" for f in files_in(day) if b"\r\n" in (day / f).read_bytes()]
    return problems


def shellcheck(days: list[Path]) -> dict[str, list[str]]:
    """ShellCheck's complaints about the days' scripts, by day. It runs in the practice image."""
    scripts = [str(p.relative_to(ROOT)) for d in days for p in [*d.glob("solution/**/*.sh"), d / "setup.sh"] if p.is_file()]
    found: dict[str, list[str]] = defaultdict(list)
    if scripts:
        p = subprocess.run(["docker", "run", "--rm", "-v", f"{ROOT}:/course:ro", "-w", "/course", "devops-lab-server",
                            "shellcheck", "-f", "gcc", "-s", "bash", *scripts], capture_output=True, text=True)
        for line in (p.stdout + p.stderr).splitlines():
            found["/".join(line.split("/")[:2])].append(f"ShellCheck: {line}")
    return found


def run_pytest(days: list[Path], which: str) -> dict[str, list[dict]]:
    """Run the days' tests against "starter" or "solution". Returns each day's outcomes, by day folder."""
    with tempfile.NamedTemporaryFile(suffix=".jsonl", delete=False) as report:
        path = report.name
    env = {**os.environ, "LAB_TARGET": which, "LAB_REQUIRE": "1", "LAB_REPORT": path}
    workers = os.environ.get("LAB_WORKERS", "4")
    subprocess.run([sys.executable, "-m", "pytest", "-q", "-n", workers, "--dist", "loadfile", "--tb=no", "-p", "no:cacheprovider",
                    *[str(d / "test_day.py") for d in days]], cwd=ROOT, env=env, stdout=subprocess.DEVNULL)
    by_day: dict[str, list[dict]] = defaultdict(list)
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        entry = json.loads(line)
        by_day[entry["nodeid"].split("/test_day.py")[0]].append(entry)
    os.unlink(path)
    return by_day


def main(argv: list[str]) -> int:
    """Check the days in `argv`, print a line for each, and return the exit status."""
    if any(not re.fullmatch(r"\d+(-\d+)?", a) for a in argv):
        print(__doc__)
        return 2
    days = chosen_days(argv)
    if not days:
        print("No days found.")
        return 1
    key = {d: str(d.relative_to(ROOT)) for d in days}
    problems: dict[str, list[str]] = defaultdict(list)
    for day in days:
        problems[key[day]] += check_files(day)
    for name, lines in shellcheck(days).items():
        problems[name] += lines
    testable = [d for d in days if (d / "test_day.py").is_file()]
    solution, starter = run_pytest(testable, "solution"), run_pytest(testable, "starter")
    total = 0
    for day in testable:
        name = key[day]
        total += len(solution[name])
        if not solution[name]:
            problems[name].append("no tests ran against solution/")
        problems[name] += [f"solution {t['outcome']} ({t['when']}): {t['nodeid'].split('::', 1)[1]}"
                           for t in solution[name] if t["outcome"] != "passed"]
        problems[name] += [f"starter {t['outcome']}, so the test proves nothing: {t['nodeid'].split('::', 1)[1]}"
                           for t in starter[name] if t["outcome"] != "failed" and not t["passes_on_starter"]]
    for day in days:
        print(("FAIL " if problems[key[day]] else "ok   ") + key[day])
        for problem in problems[key[day]]:
            print(f"       {problem}")
    bad = sum(bool(problems[key[d]]) for d in days)
    print(f"\n{len(days)} days, {total} tests, {bad} with problems.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
