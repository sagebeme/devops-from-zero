"""Day 46: Take Its Temperature. The questions are tried on made-up numbers, where the right answer is known."""

import json

import pytest

SERIES = {
    'duka_requests_total{job="shop",method="GET",status="200"}': "0+54x120",
    'duka_requests_total{job="shop",method="GET",status="500"}': "0+3x120",
    'duka_requests_total{job="shop",method="POST",status="503"}': "0+3x120",
    'duka_request_seconds_total{job="shop"}': "0+1.2x120",
    'node_filesystem_avail_bytes{job="node",mountpoint="/"}': "8000-10x120",
    'node_filesystem_size_bytes{job="node",mountpoint="/"}': "20000+0x120",
    'node_filesystem_avail_bytes{job="node",mountpoint="/boot"}': "1+0x120",
    'node_filesystem_size_bytes{job="node",mountpoint="/boot"}': "100+0x120",
}


def ask(server, query, answer):
    """Fail unless `query` gives `answer` after an hour of the made-up numbers, one visit a minute."""
    test = {"evaluation_interval": "1m", "tests": [{
        "interval": "1m", "input_series": [{"series": s, "values": v} for s, v in SERIES.items()],
        "promql_expr_test": [{"expr": f"round(sum({query}), 0.01)", "eval_time": "1h",
                              "exp_samples": [{"labels": "{}", "value": answer}]}]}]}
    result = server.run("cat > q.json && promtool test rules q.json", stdin=json.dumps(test))
    assert result.code == 0, result.out + result.err


def queries(target):
    lines = (target / "queries.txt").read_text().splitlines()
    return dict((part.strip() for part in ln.split(":", 1)) for ln in lines if ln.strip() and not ln.startswith("#"))


@pytest.fixture(scope="module")
def mon(servers):
    servers["mon-01"].script("install.sh").check()
    return servers["mon-01"]


def test_it_visits_all_three(mon):
    up = """curl -s 'http://127.0.0.1:9090/api/v1/query?query=up' | jq -r '.data.result[] | .metric.job + " " + .value[1]' | sort"""
    assert mon.wait(f'[ "$({up})" = "$(printf "node 1\\nprometheus 1\\nshop 1")" ]', 20), mon.run(up).out


def test_it_is_private_and_not_root(mon, servers):
    assert mon.wait("nc -z 127.0.0.1 9090", 10)
    assert servers["web-01"].run("nc -z -w 1 mon-01 9090").code != 0
    assert mon.run("ps -o user= -C prometheus").out.strip() == "prometheus"
    assert mon.run("systemctl is-enabled prometheus").out == "enabled\n"


@pytest.mark.parametrize("name, answer", [("requests_per_second", 1), ("error_percent", 10), ("average_ms", 20), ("disk_free_percent", 37)])
def test_the_questions(server, target, name, answer):
    ask(server, queries(target)[name] or "nothing", answer)


def test_kata_will_it_fill_up(server, target):
    query = [ln for ln in (target / "kata.txt").read_text().splitlines() if ln.strip() and not ln.startswith("#")]
    assert query, "no question yet"
    text = query[0].replace('mountpoint="/"', 'mountpoint="/",job="node"')
    ask(server, text, 5000)
