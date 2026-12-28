#!/usr/bin/env python3
"""Writes what the website and the source list are made of: site/assets/course.js (phases and days, from SYLLABUS.md
and the folders) and SOURCES.md (every link in the lessons' "Sources" sections). Both are committed.

    python3 tools/sitedata.py           # write them
    python3 tools/sitedata.py --check   # fail if one is out of date (CI runs this)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = [
    ("README.md", "About the course, and setting up"),
    ("SYLLABUS.md", "All seventy days"),
    ("GLOSSARY.md", "Glossary"),
    ("CODING-RULES.md", "How we write things"),
    ("WORKING-WITH-AI.md", "Learning with AI tools"),
    ("SOURCES.md", "Sources"),
]


def section(readme: str, heading: str) -> str:
    """The text under "## heading", up to the next heading."""
    found = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", readme, re.S | re.M)
    if not found:
        raise SystemExit(f"no section '{heading}'")
    return found.group(1).strip()


def build() -> dict:
    """Everything the website knows about the course."""
    phases, days = [], []
    parts = re.split(r"^## Phase ", (ROOT / "SYLLABUS.md").read_text(encoding="utf-8"), flags=re.M)[1:]
    for number, (part, folder) in enumerate(zip(parts, sorted(ROOT.glob("phase-*")), strict=True), 1):
        numbers = []
        for row in re.finditer(r"^\| (\d+) \| (.+?) \| (.+) \|$", part, re.M):
            day = next(folder.glob(f"day-{int(row[1]):03d}-*"))
            readme = (day / "README.md").read_text(encoding="utf-8")
            files = sorted(p.relative_to(day / "starter").as_posix() for p in (day / "starter").rglob("*") if p.is_file())
            days.append({
                "day": int(row[1]), "phase": number, "title": row[2], "teaches": row[3],
                "dir": f"{folder.name}/{day.name}", "servers": servers(day), "files": files,
                "kata": re.search(r"^## The kata: (.+)$", readme, re.M)[1],
            })
            numbers.append(int(row[1]))
        phases.append({
            "phase": number, "title": part.split("\n", 1)[0].split(": ", 1)[1], "dir": folder.name,
            "learn": re.search(r"^Learn: (.+?)\s*$", part, re.M)[1], "ends": re.search(r"^Ends with: (.+)$", part, re.M)[1],
            "first": numbers[0], "last": numbers[-1],
        })
    guides = [{"path": path, "title": title} for path, title in GUIDES]
    guides += [{"path": f"{p['dir']}/README.md", "title": f"Phase {p['phase']}: {p['title']}"} for p in phases]
    return {"phases": phases, "days": days, "guides": guides}


def servers(day: Path) -> list[str]:
    """The names of the day's practice servers. From Day 59 on some days have none: they use the laptop's Docker."""
    if re.search(r"^def .*\b(laptop|cluster)\b", (day / "test_day.py").read_text(encoding="utf-8"), re.M):
        return []
    env = day / "lab.env"
    found = re.search(r'^SERVERS="?([^"\n]+)', env.read_text(encoding="utf-8"), re.M) if env.is_file() else None
    return found[1].split() if found else ["web-01"]


def sources(course: dict) -> str:
    """SOURCES.md: each lesson's links, by day."""
    lines = ["# Sources", "", "Where the facts in each lesson come from. Official documentation first. "
             "This list is made from the lessons by `tools/sitedata.py`.", ""]
    for phase in course["phases"]:
        lines += [f"## Phase {phase['phase']}: {phase['title']}", ""]
        for day in (d for d in course["days"] if d["phase"] == phase["phase"]):
            text = section((ROOT / day["dir"] / "README.md").read_text(encoding="utf-8"), "Sources")
            links = re.findall(r"\[(?:[^\]]+)\]\(https?://[^)\s]+\)", text)
            if links:
                lines.append(f"- **Day {day['day']}**: " + " · ".join(links))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    """Write both files, or with --check only compare. Returns 1 if --check finds a difference."""
    course = build()
    wanted = {
        ROOT / "site/assets/course.js": "// Made by tools/sitedata.py from SYLLABUS.md and the lessons. Don't edit.\n"
        f"window.COURSE = {json.dumps(course, indent=1, ensure_ascii=False)};\n",
        ROOT / "SOURCES.md": sources(course),
    }
    if "--check" in sys.argv[1:]:
        old = [f for f, text in wanted.items() if not f.is_file() or f.read_text(encoding="utf-8") != text]
        for file in old:
            print(f"{file.relative_to(ROOT)} is out of date. Run python3 tools/sitedata.py")
        return 1 if old else 0
    for file, text in wanted.items():
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")
        print(f"wrote {file.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
