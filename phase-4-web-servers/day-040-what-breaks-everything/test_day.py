"""Day 40: What Breaks Everything? These tests read your drawing; no servers needed."""

import re

import pytest


def arrows(path):
    return re.findall(r"^\s*([\w-]+)\s*-->\s*([\w-]+)\s*$", path.read_text(), re.M)


def reaches_a_database(edges, without=None):
    seen, todo = set(), ["visitor"]
    while todo:
        here = todo.pop()
        if here in seen or here == without:
            continue
        seen.add(here)
        todo += [b for a, b in edges if a == here]
    return any(n.startswith("db-") for n in seen)


def weak_spots(edges):
    machines = {n for edge in edges for n in edge} - {"visitor"}
    return {m for m in machines if not reaches_a_database(edges, without=m)}


@pytest.fixture
def better(target):
    edges = arrows(target / "better.mmd")
    assert edges, "no arrows found: write one per line, like  visitor --> lb-01"
    return edges


def test_the_weak_spots_today(day, target):
    answer = {ln.strip() for ln in (target / "spof.txt").read_text().splitlines() if ln.strip() and not ln.startswith("#")}
    assert answer == weak_spots(arrows(day / "today.mmd"))


def test_nothing_breaks_everything(better):
    assert reaches_a_database(better)
    assert weak_spots(better) == set(), "covering this machine cuts the visitor off"


def test_it_is_a_sensible_drawing(better):
    machines = {n for edge in better for n in edge} - {"visitor"}
    assert len(machines) <= 7
    allowed = {("visitor", "lb"), ("lb", "web"), ("web", "db"), ("db", "db")}
    for a, b in better:
        assert (a.split("-")[0], b.split("-")[0]) in allowed, f"{a} shouldn't talk to {b}"


def test_every_new_machine_has_a_reason(day, target, better):
    old = {n for edge in arrows(day / "today.mmd") for n in edge}
    new = {n for edge in better for n in edge} - old
    reasons = dict(re.findall(r"^([\w-]+):\s*(\S.{14,})$", (target / "why.md").read_text(), re.M))
    assert new and new <= set(reasons)


def test_kata_the_sums(target):
    answers = [ln.split("=")[1].strip().rstrip("%") for ln in (target / "kata.txt").read_text().splitlines() if "=" in ln]
    assert answers == ["97.03", "99.75", "98.99"]
