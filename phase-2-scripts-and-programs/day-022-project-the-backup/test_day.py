"""Day 22: Project: The Backup That Runs Itself."""

BACKUPS = "/var/backups/duka"


def listing(box):
    return box.run(f"ls {BACKUPS}", user="root").lines


def test_backup_and_restore(box):
    path = box.script("backup.sh", user="root").check().lines[-1]
    assert path.startswith(f"{BACKUPS}/duka-20")
    before = box.run("cd /srv/duka/data && find . -type f | sort | xargs -d '\\n' cat").check().out
    box.run("echo damage > /srv/duka/data/orders.txt; rm -r /srv/duka/data/2026; echo x > /srv/duka/data/extra", user="root").check()
    box.script("restore.sh", path, user="root").check()
    assert box.run("cd /srv/duka/data && find . -type f | sort | xargs -d '\\n' cat").check().out == before
    assert box.run("ls -A /srv/duka").lines == ["data"], "tidy up what you unpacked"


def test_it_keeps_the_newest_seven(box):
    old = [f"duka-2026-01-{d:02}_020000.tar.gz" for d in range(1, 11)]
    box.run(f"mkdir -p {BACKUPS} && cd {BACKUPS} && touch {' '.join(old)} notes.txt", user="root").check()
    new = box.script("backup.sh", user="root").check().lines[-1].split("/")[-1]
    assert listing(box) == sorted([*old[-6:], new, "notes.txt"])


def test_a_failed_backup_fails_and_deletes_nothing(box):
    old = [f"duka-2026-01-{d:02}_020000.tar.gz" for d in range(1, 11)]
    box.run(f"mkdir -p {BACKUPS} && cd {BACKUPS} && touch {' '.join(old)} && mv /srv/duka/data /srv/duka/gone", user="root").check()
    assert box.script("backup.sh", user="root").code != 0
    assert listing(box) == old


def test_a_damaged_backup_is_refused(box):
    path = box.script("backup.sh", user="root").check().lines[-1]
    box.run(f"head -c 80 {path} > /tmp/bad.tar.gz", user="root").check()
    for args in (["/tmp/bad.tar.gz"], ["/tmp/none.tar.gz"], []):
        assert box.script("restore.sh", *args, user="root").code != 0
        assert "2 x sugar" in box.run("cat /srv/duka/data/orders.txt").check().out


def test_installed_and_scheduled(server):
    server.script("install.sh").check()
    assert server.run("systemctl is-active duka-backup.timer").out == "active\n"
    assert server.run("systemctl is-enabled duka-backup.timer").out == "enabled\n"
    spec = server.run("systemctl show duka-backup.timer -p TimersCalendar -p Persistent").out
    assert "*-*-* 02:00:00" in spec and "Persistent=yes" in spec
    server.run("systemctl start duka-backup.service", user="root").check()
    assert len(listing(server)) == 1
    path = f"{BACKUPS}/{listing(server)[0]}"
    server.run(f"duka-restore {path}", user="root").check()


def test_kata_how_old_is_it(box):
    assert box.script("kata.sh", "/home/amina").code == 1
    box.run("touch -d '27 hours ago' duka-a.tar.gz; touch notes.txt").check()
    assert box.script("kata.sh", "/home/amina").out == "stale\n"
    box.run("touch -d '25 hours ago' duka-b.tar.gz").check()
    assert box.script("kata.sh", "/home/amina").check().out == "fresh\n"
