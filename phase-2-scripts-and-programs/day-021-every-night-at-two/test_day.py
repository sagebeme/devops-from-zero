"""Day 21: Every Night at Two."""


def test_crontab(server):
    server.run("crontab /work/0-duka.crontab").check()
    jobs = {}
    for line in server.run("crontab -l").check().lines:
        if line.strip() and not line.startswith("#"):
            *when, command = line.split(None, 5)
            jobs[command.split("/")[-1]] = (when, command)
    assert set(jobs) == {"fetch-prices", "clear-photos", "check-stock"}
    assert jobs["fetch-prices"] == (["45", "5", "*", "*", "*"], "/srv/duka/fetch-prices")
    assert jobs["clear-photos"][0][:4] == ["0", "23", "*", "*"]
    assert jobs["clear-photos"][0][4].lower() in ("0", "7", "sun")
    assert jobs["check-stock"][0] in (["*/10", "*", "*", "*", "*"], ["0,10,20,30,40,50", "*", "*", "*", "*"])
    assert "flock -n /tmp/check-stock.lock" in jobs["check-stock"][1]


def test_the_timer_is_on(server):
    server.script("2-install.sh").check()
    assert server.run("systemctl is-enabled duka-report.timer").out == "enabled\n"
    assert server.run("systemctl is-active duka-report.timer").out == "active\n"


def test_the_timer_fires_at_the_right_times(server):
    server.script("2-install.sh").check()
    spec = server.run("systemctl show duka-report.timer -p TimersCalendar -p Persistent").check().out
    assert "Mon..Sat *-*-* 20:30:00" in spec
    assert "Persistent=yes" in spec


def test_the_service_runs_once_as_amina(server):
    server.script("2-install.sh").check()
    server.run("systemctl start duka-report.service", user="root").check()
    server.run("journalctl --sync", user="root")
    assert "report ran as amina" in server.run("journalctl -u duka-report -o cat --no-pager", user="root").out
    assert server.run("systemctl show duka-report -p Type --value").out == "oneshot\n"


def test_kata_when_is_that(target):
    text = (target / "kata.txt").read_text()
    answers = dict(ln.rsplit("=", 1) for ln in text.splitlines() if "=" in ln)
    assert [a.strip() for a in answers.values()] == ["09:20", "4", "5", "03:00"]
