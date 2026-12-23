"""Day 57: The Memory and the Mould. Needs internet, to fetch the providers. Rents nothing."""

import json

import pytest


@pytest.fixture(scope="module")
def tofu(servers, day):
    """The files in ~/tofu, with the given tests, and the providers fetched."""
    server = next(iter(servers.values()))
    server.run("cp -r --no-preserve=mode /work ~/tofu && cp /day/starter/shop.tftest.hcl ~/tofu/").check()
    server.run("cd ~/tofu && tofu init -no-color -input=false", timeout=120).check()
    return server


def test_against_the_pretend_cloud(tofu):
    result = tofu.run("cd ~/tofu && tofu test -no-color", timeout=120)
    assert result.code == 0, result.out + result.err


def test_the_module(tofu, target):
    text = (target / "modules/server/main.tf").read_text()
    for part in ('resource "hcloud_server" "this"', "firewall_ids", '"cx23"', 'project = "duka"', 'output "address"'):
        assert part in text
    assert "for_each" in (target / "main.tf").read_text()


def test_tidy(tofu):
    tofu.run("cd ~/tofu && tofu fmt -check -recursive && tofu validate").check()
    assert tofu.run("grep -c resource ~/tofu/main.tf").out.strip() != "0"


def test_git_never_sees_the_state(tofu):
    tofu.run("cd ~/tofu && git init -q && touch terraform.tfstate terraform.tfstate.backup").check()
    seen = tofu.run("cd ~/tofu && git status --porcelain -uall").check().out
    assert "tfstate" not in seen and ".terraform/" not in seen and ".terraform.lock.hcl" in seen


def test_kata_the_same_thing(tofu):
    old = "cp -r --no-preserve=mode /day/starter/kata ~/kata && cd ~/kata && tofu init -input=false && tofu apply -auto-approve"
    tofu.run(old, timeout=120).check()
    tofu.run("cp --no-preserve=mode /work/kata/main.tf ~/kata/").check()
    tofu.run("cd ~/kata && tofu plan -out=p").check()
    changes = json.loads(tofu.run("cd ~/kata && tofu show -json p").check().out)["resource_changes"]
    assert [(c["address"], c["change"]["actions"]) for c in changes] == [("random_pet.shop_name", ["no-op"])]
