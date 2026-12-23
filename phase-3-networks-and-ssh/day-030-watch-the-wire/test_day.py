"""Day 30: Watch the Wire."""

LOG = "/var/log/duka-auth.log"
SYN = "'tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn'"


def record(server):
    server.run("test -s /tmp/test.pcap || (timeout 4 tcpdump -i any -w /tmp/test.pcap port 80 2> /dev/null; chmod 644 /tmp/test.pcap)",
               user="root").check()
    return "/tmp/test.pcap"


def test_listen(server):
    server.script("0-listen.sh").check()
    packets = server.run("tcpdump -n -r /tmp/web.pcap 2> /dev/null | wc -l", user="root").check().out
    assert int(packets) > 10


def test_read_the_password(server):
    assert server.script("1-read_the_password.sh", record(server)).check().out.strip() == "wanjiru:maziwa-lala"


def test_count_calls(server):
    path = record(server)
    want = int(server.run(f"tcpdump -n -r {path} {SYN} 2> /dev/null | wc -l").out)
    assert want >= 2
    assert int(server.script("2-count_calls.sh", path).check().out) == want


def test_who_is_guessing(server):
    assert server.script("3-who_is_guessing.sh", LOG).check().lines == ["9 203.0.113.50", "6 198.51.100.9"]


def test_kata_what_do_they_try(server):
    assert server.script("kata.sh", LOG).check().lines == ["root", "oracle", "test"]
