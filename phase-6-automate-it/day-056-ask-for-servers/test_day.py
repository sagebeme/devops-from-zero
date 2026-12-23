"""Day 56: Ask for Servers. Needs internet, to fetch the providers."""

import pytest


@pytest.fixture(scope="module")
def applied(servers):
    server = next(iter(servers.values()))
    assert server.run("grep -c '^resource ' /work/main.tf").out.strip() != "0", "main.tf describes nothing yet"
    server.run("cp -r --no-preserve=mode /work ~/tofu && cd ~/tofu && tofu init -no-color -input=false", timeout=120).check()
    server.run("cd ~/tofu && tofu apply -no-color -auto-approve", timeout=60).check()
    return server


def token(server):
    return server.run("sed -n 's/^DUKA_TOKEN=//p' ~/tofu/out/duka.env").check().out.strip()


def test_the_files(applied):
    assert applied.run("stat -c %a ~/tofu/out/inventory.yml ~/tofu/out/duka.env").lines == ["644", "600"]
    assert len(token(applied)) == 32 and token(applied).isalnum()
    hosts = applied.run("cd ~/tofu && ansible-inventory -i out/inventory.yml --graph").check().out
    assert "@web:" in hosts and "web-01" in hosts and "web-02" in hosts and "web-03" not in hosts
    assert "inventory.yml" in applied.run("cd ~/tofu && tofu output -raw inventory_file").check().out


def test_tidy_and_valid(applied):
    applied.run("cd ~/tofu && tofu fmt -check && tofu validate").check()


def test_applying_again_changes_nothing(applied):
    assert applied.run("cd ~/tofu && tofu plan -no-color -detailed-exitcode").code == 0


def test_one_more_server_keeps_the_token(applied):
    before = token(applied)
    applied.run("""cd ~/tofu && tofu apply -no-color -auto-approve -var 'web_servers=["web-01","web-02","web-03"]'""").check()
    assert "web-03" in applied.run("cat ~/tofu/out/inventory.yml").out and token(applied) == before


def test_kata_in_step(applied):
    applied.run("cd ~/tofu && tofu apply -no-color -auto-approve").check()
    good = applied.script("kata.sh", "/home/amina/tofu")
    assert (good.out, good.code) == ("in step\n", 0)
    applied.run("rm ~/tofu/out/inventory.yml; mkdir ~/empty; echo 'nonsense' > ~/empty/a.tf").check()
    drift, error = applied.script("kata.sh", "/home/amina/tofu"), applied.script("kata.sh", "/home/amina/empty")
    assert (drift.out, drift.code, error.out, error.code) == ("drift\n", 1, "error\n", 2)
