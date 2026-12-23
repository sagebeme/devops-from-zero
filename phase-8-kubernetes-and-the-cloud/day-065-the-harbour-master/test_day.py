"""Day 65: The Harbour Master. Starts a Kubernetes cluster on your computer (about 1 GB of memory), and removes it at the end."""

import json
import time

import pytest


@pytest.fixture(scope="module")
def shop(cluster):
    cluster.run("kubectl apply -f shop.yaml").check()
    ready = cluster.run("kubectl rollout status deployment/shop --timeout=90s", timeout=100)
    assert ready.code == 0, ready.err + cluster.run("kubectl describe pods | tail -n 20").out
    return cluster


def pods(shop):
    """The pods that are ready. One that's shutting down still says Running for a while: its deletionTimestamp gives it away."""
    found = json.loads(shop.run("kubectl get pods -l app=shop -o json").check().out)["items"]
    return [f"pod/{p['metadata']['name']}" for p in found if "deletionTimestamp" not in p["metadata"]
            and any(c["type"] == "Ready" and c["status"] == "True" for c in p["status"].get("conditions", []))]


def test_two_shops_that_answer(shop):
    found = pods(shop)
    assert len(found) == 2
    ask = "python -c \"import urllib.request as u; print(u.urlopen('http://127.0.0.1:8000/').read().decode())\""
    for pod in found:
        assert "Unga 2kg" in shop.run(f"kubectl exec {pod} -- {ask}").check().out


def test_it_heals(shop):
    old = pods(shop)
    shop.run(f"kubectl delete {old[0]} --wait=false").check()
    end = time.monotonic() + 60
    while len(pods(shop)) < 2 and time.monotonic() < end:
        time.sleep(0.5)
    assert len(pods(shop)) == 2 and old[0] not in pods(shop)


def test_limits_and_rights(shop):
    spec = json.loads(shop.run("kubectl get deployment shop -o json").check().out)["spec"]["template"]["spec"]["containers"][0]
    assert spec["resources"] == {"requests": {"cpu": "100m", "memory": "64Mi"}, "limits": {"memory": "192Mi"}}
    rights = spec["securityContext"]
    assert rights["runAsNonRoot"] is True and rights["allowPrivilegeEscalation"] is False
    assert rights["capabilities"]["drop"] == ["ALL"]


def test_count(shop):
    shop.run("bash count.sh 3").check()
    assert len(pods(shop)) == 3
    shop.run("bash count.sh 2").check()
    assert shop.wait("[ $(kubectl get pods -l app=shop -o name | wc -l) = 2 ]", 60)


def test_kata_every_night_at_two(cluster):
    cluster.run("kubectl apply -f kata.yaml").check()
    spec = json.loads(cluster.run("kubectl get cronjob stocktake -o json").check().out)["spec"]
    assert (spec["schedule"], spec["timeZone"], spec["concurrencyPolicy"]) == ("0 2 * * *", "Africa/Nairobi", "Forbid")
    cluster.run("kubectl create job try --from=cronjob/stocktake && kubectl wait --for=condition=complete job/try --timeout=60s").check()
    assert cluster.run("kubectl logs job/try").out == "counted\n"
