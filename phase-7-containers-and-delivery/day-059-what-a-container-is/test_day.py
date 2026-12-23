"""Day 59: What a Container Is. Runs on your own computer, and removes what it made."""


def test_page(laptop):
    name = laptop.name + "-page"
    laptop.run(f"bash 1-page.sh {name} {laptop.port}").check()
    assert laptop.wait(f"curl -s http://127.0.0.1:{laptop.port}/ | grep -q Karibu")
    facts = laptop.run(f"docker inspect -f '{{{{.HostConfig.Memory}}}} {{{{range .Mounts}}}}{{{{.RW}}}}{{{{end}}}}' {name}").check().out
    assert facts == f"{64 * 1024 * 1024} false\n"
    assert laptop.run(f"docker port {name}").lines == [f"80/tcp -> 127.0.0.1:{laptop.port}"], "only this laptop may reach it"


def test_notes_stay(laptop):
    volume = laptop.name + "-notes"
    assert laptop.run(f"bash 2-notes.sh {volume} 'Order more unga'").check().lines == ["Order more unga"]
    assert laptop.run(f"bash 2-notes.sh {volume} \"Ring \\$HOME's owner\"").check().lines == ["Order more unga", "Ring $HOME's owner"]
    assert laptop.run(f"docker ps -aq --filter volume={volume}").out == "", "the containers should be gone"


def test_locked(laptop):
    assert laptop.run("bash 3-locked.sh echo 'two words'").check().out == "two words\n"
    assert laptop.run("bash 3-locked.sh id -u").out == "1000\n"
    assert laptop.run("bash 3-locked.sh touch /tmp/x").code != 0, "it could write"
    assert laptop.run("bash 3-locked.sh ls /sys/class/net").out == "lo\n", "it has a network"
    status = laptop.run("bash 3-locked.sh cat /proc/self/status /sys/fs/cgroup/memory.max /sys/fs/cgroup/pids.max").out
    assert "CapBnd:\t0000000000000000" in status and status.splitlines()[-2:] == [str(64 * 1024 * 1024), "50"]


def test_kata_the_inspector(laptop):
    good, bad = laptop.name + "-good", laptop.name + "-bad"
    laptop.run(f"docker create --name {good} --user 1000 --memory 32m alpine:3.23 true").check()
    laptop.run(f"docker create --name {bad} --privileged -v /var/run/docker.sock:/var/run/docker.sock alpine:3.23 true").check()
    fine, risky = laptop.run(f"bash kata.sh {good}"), laptop.run(f"bash kata.sh {bad}")
    assert (fine.out, fine.code) == ("", 0)
    assert (risky.lines, risky.code) == (["runs as root", "no memory limit", "privileged", "holds the Docker socket"], 1)
