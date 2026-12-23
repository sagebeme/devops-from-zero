"""Day 67: Change the Tyre While Driving. Starts a Kubernetes cluster on your computer, and removes it at the end."""

import json

import pytest

CUSTOMER = """
import time, urllib.request
while True:
    try:
        page = urllib.request.urlopen("http://shop/", timeout=3).read().decode()
        print("ok", page.split("Version ")[1].split(",")[0], flush=True)
    except Exception as error:
        print("error", error, flush=True)
    time.sleep(0.05)
"""


@pytest.fixture(scope="module")
def shop(cluster):
    """The shop, and a customer who asks all the time and notes the answers."""
    cluster.run("kubectl apply -f shop.yaml").check()
    ready = cluster.run("kubectl rollout status deployment/shop --timeout=90s", timeout=100)
    assert ready.code == 0, ready.err + cluster.run("kubectl describe pods | tail -n 20").out
    cluster.run("cat > /tmp/$$.py && kubectl create configmap customer --from-file=c.py=/tmp/$$.py; rm /tmp/$$.py", stdin=CUSTOMER).check()
    pod = {"spec": {"containers": [{"name": "customer", "image": "duka-kube:1.0", "command": ["python", "/c/c.py"],
                                    "volumeMounts": [{"name": "c", "mountPath": "/c"}]}],
                    "volumes": [{"name": "c", "configMap": {"name": "customer"}}]}}
    cluster.run(f"kubectl run customer --image=duka-kube:1.0 --overrides='{json.dumps(pod)}'").check()
    assert cluster.wait("kubectl logs customer | grep -q ok", 60)
    return cluster


def seen(shop):
    """What the customer has seen so far: each different answer once."""
    return set(shop.run("kubectl logs customer").check().lines)


def test_an_update_nobody_notices(shop):
    shop.run("bash update.sh 1.1").check()
    assert shop.wait("kubectl logs customer --tail=1 | grep -q 'ok 1.1'", 30)
    assert seen(shop) == {"ok 1.0", "ok 1.1"}


def test_a_sick_version_never_meets_a_customer(shop):
    result = shop.run("bash update.sh 1.2")
    assert result.code == 1
    assert shop.run("kubectl get deployment shop -o jsonpath='{.spec.template.spec.containers[0].image}'").out == "duka-kube:1.1"
    assert seen(shop) == {"ok 1.0", "ok 1.1"}


def test_the_right_questions(shop):
    spec = json.loads(shop.run("kubectl get deployment shop -o json").check().out)["spec"]
    box = spec["template"]["spec"]["containers"][0]
    assert box["readinessProbe"]["httpGet"]["path"] == "/readyz" and box["readinessProbe"]["periodSeconds"] == 2
    assert box["livenessProbe"]["httpGet"]["path"] == "/healthz", "liveness must not ask about the data"
    assert spec["strategy"]["rollingUpdate"] == {"maxSurge": 1, "maxUnavailable": 0}


def test_kata_never_both(shop):
    shop.run("kubectl apply -f kata.yaml").check()
    assert shop.wait("[ \"$(kubectl get pdb shop -o jsonpath='{.status.disruptionsAllowed} {.status.expectedPods}')\" = '1 2' ]", 60)
