"""Day 51: Write It Down."""

import pytest

SITE = "/etc/nginx/sites-available/duka"
REPO = "/home/amina/server"


@pytest.fixture
def repo(server):
    server.run(f"rm -rf {REPO}; sed -i 's/body_size .*;/body_size 1m;/' {SITE}; systemctl reload nginx", user="root").check()
    server.script("1-start-repo.sh", REPO).check()
    return server


def reloads(server):
    return int(server.run("journalctl -u nginx -o cat | grep -c '^Reloaded'", user="root").out)


def commit_limit(server, value):
    server.run(f"cd {REPO} && sed -i 's/body_size .*;/body_size {value};/' files{SITE} && git commit -qam 'Change the limit'").check()


def test_start_repo(repo):
    repo.run(f"cmp {SITE} {REPO}/files{SITE}").check()
    repo.script("1-start-repo.sh", REPO).check()
    assert len(repo.run(f"git -C {REPO} log --oneline").check().lines) == 1
    assert repo.run(f"cd {REPO} && touch shop.env tls.key && git status --porcelain").check().out == ""


def test_deploy_changes_only_what_differs(repo):
    before = reloads(repo)
    assert repo.script("2-deploy.sh", REPO).check().out == ""
    assert reloads(repo) == before, "nothing changed, so there's no reason to reload"
    commit_limit(repo, "5m")
    assert repo.script("2-deploy.sh", REPO).check().lines == [SITE]
    assert "5m" in repo.run(f"cat {SITE}").out and reloads(repo) == before + 1


def test_check_finds_drift_and_touches_nothing(repo):
    assert repo.script("2-deploy.sh", "--check", REPO).code == 0
    repo.run(f"sed -i 's/body_size .*;/body_size 99m;/' {SITE}", user="root").check()
    result = repo.script("2-deploy.sh", "--check", REPO)
    assert (result.lines, result.code) == ([SITE], 1)
    assert "99m" in repo.run(f"cat {SITE}").out


def test_a_broken_setting_never_goes_live(repo):
    before = reloads(repo)
    commit_limit(repo, "lots")
    assert repo.script("2-deploy.sh", REPO).code != 0
    assert reloads(repo) == before
    assert "Duka Letu" in repo.run("curl -s http://localhost/").out


def test_kata_undo(repo):
    commit_limit(repo, "7m")
    repo.script("2-deploy.sh", REPO).check()
    repo.script("kata.sh", REPO).check()
    assert "body_size 1m" in repo.run(f"cat {SITE}").out
    assert len(repo.run(f"git -C {REPO} log --oneline").lines) == 3
