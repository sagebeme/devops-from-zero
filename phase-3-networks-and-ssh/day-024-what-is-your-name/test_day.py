"""Day 24: What's Your Name?"""

ZONE = "/day/solution/3-dukaletu.zone"


def test_ask_dns(server, servers):
    assert server.script("0-ask_dns.sh", "web-02").check().out.strip() == servers["web-02"].ip


def test_add_name(server):
    for _ in range(2):
        server.script("1-add_name.sh", "203.0.113.10", "shop.duka.test").check()
    server.script("1-add_name.sh", "203.0.113.11", "duka.test").check()
    hosts = server.run("cat /etc/hosts").out
    assert hosts.count("shop.duka.test") == 1
    assert "127.0.0.1" in hosts, "keep what was there"
    assert server.run("getent hosts shop.duka.test").check().out.split()[0] == "203.0.113.10"


def test_same_answer(server):
    assert server.script("2-same_answer.sh", "web-02").check().out == "same\n"
    server.run("echo '203.0.113.99 web-02' | tee -a /etc/hosts", user="root").check()
    assert server.script("2-same_answer.sh", "web-02").check().out == "different\n"


def test_zone(server):
    out = server.run("named-checkzone -q -D dukaletu.example /work/3-dukaletu.zone").check().out
    records = {tuple(ln.split()[i] for i in (0, 3)): " ".join(ln.split()[4:]) for ln in out.splitlines()}
    assert records.get(("dukaletu.example.", "A")) == "203.0.113.10"
    assert records.get(("www.dukaletu.example.", "CNAME")) == "dukaletu.example."
    assert records.get(("dukaletu.example.", "MX")) == "10 mail.dukaletu.example."
    assert records.get(("mail.dukaletu.example.", "A")) == "203.0.113.20"


def test_kata_every_kind(server):
    assert server.script("kata.sh", ZONE).check().lines == ["A", "CNAME", "MX", "NS", "SOA"]
