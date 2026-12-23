"""Day 12: Project: Who Visited Duka Letu?"""

import re
from collections import Counter

LOG = "/var/log/duka/access.log"


def expected(text):
    """The report, worked out a second way, so the test doesn't trust the solution."""
    rows = [re.match(r'(\S+) .*?:(\d\d):.*?"GET (\S+) .*?" (\d+) ', ln).groups() for ln in text.splitlines()]
    pages = Counter(p.split("?")[0] for _, _, p, _ in rows)
    missing = Counter(p.split("?")[0] for _, _, p, s in rows if s == "404")
    hours = Counter(h for _, h, _, _ in rows)

    def ranked(counter):
        return [f"  {n} {p}" for p, n in sorted(counter.items(), key=lambda i: (-i[1], i[0]))]

    return ["Duka Letu visitors report", f"Requests: {len(rows)}", f"Visitors: {len({r[0] for r in rows})}",
            "Top pages:", *ranked(pages)[:3], "Missing pages:", *ranked(missing),
            f"Errors: {sum(int(s) >= 500 for *_, s in rows)}", f"Busiest hour: {min(hours, key=lambda h: (-hours[h], h))}"]


def test_the_week(box):
    log = box.run(f"cat {LOG}").check().out
    assert box.script("report.sh", LOG).check().lines == expected(log)


def test_a_quiet_day_with_ties_and_no_errors(box):
    log = "".join(f'192.0.2.{i} - - [14/Mar/2026:{h}:00:00 +0300] "GET {p} HTTP/1.1" 200 5 "-" "x"\n'
                  for i, h, p in [(1, "09", "/b"), (1, "08", "/a"), (2, "09", "/b?x=1"), (3, "08", "/a"), (3, "11", "/c")])
    box.run("cat > 'quiet day.log'", stdin=log).check()
    result = box.script("report.sh", "quiet day.log").check()
    assert result.lines == expected(log)
    assert result.err == ""


def test_kata_robots_at_the_door(box):
    log = box.run(f"cat {LOG}").check().out.splitlines()
    share = round(100 * sum("bot" in ln.lower() for ln in log) / len(log))
    assert box.script("kata.sh", LOG).check().out == f"{share}%\n"
    box.run("printf 'a BOT\\nb\\nc\\nd\\n' > four.log").check()
    assert box.script("kata.sh", "four.log").check().out == "25%\n"
