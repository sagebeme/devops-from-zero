"""Day 35: The Waiter."""

import json


def use(server, name):
    server.run(f"rm -f /etc/nginx/sites-enabled/*; install -m 644 /work/{name} /etc/nginx/sites-enabled/ "
               "&& nginx -t && systemctl restart nginx && systemctl is-active -q kitchen", user="root").check()


def test_the_app_learns_who_is_asking(server):
    use(server, "shop.conf")
    seen = json.loads(server.run(f"curl -s -H 'Host: duka.test' http://{server.ip}/whoami").check().out)
    assert seen["host"] == "duka.test"
    assert seen["x-real-ip"] == server.ip
    assert seen["x-forwarded-for"] == server.ip
    assert seen["x-forwarded-proto"] == "http"


def test_static_metrics_and_size(server):
    use(server, "shop.conf")
    assert server.run("curl -s http://localhost/static/logo.txt").out == "Duka Letu logo\n"
    code = "curl -s -o /dev/null -w '%{http_code}'"
    assert server.run(f"{code} http://localhost/metrics").out == "403"
    server.run("head -c 900000 /dev/zero > small; head -c 1200000 /dev/zero > big").check()
    assert server.run(f"{code} --data-binary @small http://localhost/upload").out == "200"
    assert server.run(f"{code} --data-binary @big http://localhost/upload").out == "413"


def test_slow_and_stopped(server):
    use(server, "shop.conf")
    slow = server.run("curl -s -i http://localhost/slow").out
    assert slow.startswith("HTTP/1.1 504")
    assert "Samahani" in slow
    server.run("sed 's/8000/8999/' /work/shop.conf > /etc/nginx/sites-enabled/shop.conf && systemctl restart nginx", user="root").check()
    down = server.run("curl -s -i http://localhost/").out
    assert down.startswith("HTTP/1.1 502")
    assert "Samahani" in down


def test_kata_one_at_a_time(server):
    use(server, "kata.conf")
    codes = server.run("seq 20 | xargs -P 20 -I{} curl -s -o /dev/null -w '%{http_code}\\n' http://localhost/").out.split()
    assert 5 <= codes.count("200") <= 12
    assert codes.count("429") == 20 - codes.count("200")
    server.run("sleep 1.2")
    assert server.run("curl -s -o /dev/null -w '%{http_code}' http://localhost/").out == "200", "after a rest, they may come back"
