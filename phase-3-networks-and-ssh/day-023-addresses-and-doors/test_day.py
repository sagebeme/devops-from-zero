"""Day 23: Addresses and Doors."""


def test_my_address(servers):
    for server in servers.values():
        assert server.script("0-my_address.sh").check().out.strip() == server.ip


def test_who_is_behind(server):
    assert server.script("1-who_is_behind.sh", "22").check().out == "sshd\n"
    assert server.script("1-who_is_behind.sh", "8000").check().out == "python3\n"


def test_open_to_all(server):
    assert server.script("2-open_to_all.sh").check().lines == ["22", "8000"], "3306 is only for this server"


def test_knock(server):
    answers = {(h, p): server.script("3-knock.sh", h, p).check().out.strip()
               for h, p in [("web-02", "22"), ("web-02", "8000"), ("web-02", "3306"), ("web-02", "81"), ("127.0.0.1", "3306")]}
    assert answers == {("web-02", "22"): "open", ("web-02", "8000"): "open", ("web-02", "3306"): "closed", ("web-02", "81"): "closed",
                       ("127.0.0.1", "3306"): "open"}


def test_kata_same_street(server):
    assert server.script("kata.sh", "192.168.1.7", "192.168.1.200").check().out == "same\n"
    assert server.script("kata.sh", "192.168.1.7", "192.168.11.7").check().out == "different\n"
