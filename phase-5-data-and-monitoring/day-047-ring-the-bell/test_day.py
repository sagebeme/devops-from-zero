"""Day 47: Ring the Bell."""

import json

import pytest

SHOP, NODE = 'job="shop",instance="web-01:8000"', 'job="node",instance="web-01:9100",mountpoint="/"'


def alert_test(server, series, name, times):
    """Try alerts.yml on made-up numbers. `times` maps a moment to whether the alert should be ringing then."""
    result = {}
    for moment, _ in times.items():
        test = {"rule_files": ["alerts.yml"], "evaluation_interval": "30s", "tests": [{
            "interval": "30s", "input_series": [{"series": s, "values": v} for s, v in series.items()],
            "alert_rule_test": [{"eval_time": moment, "alertname": name, "exp_alerts": []}]}]}
        run = server.run("cp /work/alerts.yml . && cat > t.json && promtool test rules t.json", stdin=json.dumps(test))
        assert "error" not in run.err.lower() or "FAILED" in run.out + run.err, run.err
        result[moment] = run.code != 0
        if result[moment]:
            assert "summary" in run.out + run.err, "each alert needs a summary"
    assert result == times


def test_shop_down(server):
    alert_test(server, {f"up{{{SHOP}}}": "1 1 0+0x20"}, "ShopDown", {"1m30s": False, "3m": True})
    alert_test(server, {f"up{{{SHOP}}}": "1 0 1+0x20"}, "ShopDown", {"3m": False})


def test_shop_errors(server):
    def series(bad):
        return {f'duka_requests_total{{{SHOP},status="200"}}': f"0+{100 - bad}x60",
                f'duka_requests_total{{{SHOP},status="500"}}': f"0+{bad}x60"}

    alert_test(server, series(10), "ShopErrors", {"3m": False, "20m": True})
    alert_test(server, series(4), "ShopErrors", {"20m": False})


def test_disk_filling(server):
    def series(free):
        return {f"node_filesystem_avail_bytes{{{NODE}}}": f"{free}+0x60", f"node_filesystem_size_bytes{{{NODE}}}": "100+0x60"}

    alert_test(server, series(10), "DiskFilling", {"5m": False, "15m": True})
    alert_test(server, series(20), "DiskFilling", {"15m": False})


@pytest.fixture(scope="module")
def mon(servers):
    server = servers["mon-01"]
    server.script("install.sh").check()
    assert server.wait("curl -sf http://127.0.0.1:9093/-/ready && curl -sf http://127.0.0.1:3000/api/health", 90)
    return server


def test_messages_go_to_the_right_place(mon):
    add = "amtool --alertmanager.url=http://127.0.0.1:9093 alert add"
    mon.run(f"{add} alertname=TestPage severity=page --annotation=summary=now").check()
    mon.run(f"{add} alertname=TestTicket severity=ticket --annotation=summary=later").check()
    assert mon.wait("grep -q TestPage /tmp/phone && grep -q TestTicket /tmp/tickets", 30)
    assert "TestTicket" not in mon.run("cat /tmp/phone").out


def test_the_dashboard(mon, target):
    api = "curl -s -u admin:admin http://127.0.0.1:3000/api"
    assert json.loads(mon.run(f"{api}/datasources/uid/prometheus/health").check().out)["status"] == "OK"
    board = json.loads(mon.run(f"{api}/dashboards/uid/duka-shop").check().out)["dashboard"]
    exprs = {p["title"]: p["targets"][0]["expr"] for p in board["panels"]}
    assert len(exprs) == 4 and all(exprs.values()), "a panel has no question"
    for title, word in (("Requests per second", "duka_requests_total"), ("Errors, percent", "5.."),
                        ("Average time, ms", "duka_request_seconds_total"), ("Disk free, percent", "node_filesystem_avail_bytes")):
        assert word in exprs[title]
        parsed = mon.run("curl -s --data-urlencode query@- http://127.0.0.1:9090/api/v1/query", stdin=exprs[title]).out
        assert json.loads(parsed)["status"] == "success", parsed


def test_kata_sort_the_alarms(target):
    answers = [ln.rsplit("=", 1)[1].strip() for ln in (target / "kata.txt").read_text().splitlines() if "=" in ln]
    assert answers == ["page", "ticket", "nothing", "nothing", "ticket"]
