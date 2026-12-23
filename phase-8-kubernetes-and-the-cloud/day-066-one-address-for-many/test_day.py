"""Day 66: One Address for Many. Starts a Kubernetes cluster on your computer, and removes it at the end."""

import base64

import pytest

ASK = ("import sys, urllib.request as u; r = u.Request(sys.argv[1], headers=dict([sys.argv[2:4]] if sys.argv[2:] else [])); "
       "print(u.urlopen(r, timeout=3).read().decode())")


@pytest.fixture(scope="module")
def shop(cluster):
    result = cluster.run("bash deploy.sh", timeout=150)
    assert result.code == 0, result.err + cluster.run("kubectl describe pods | tail -n 20").out
    for name, label in (("customer", "door"), ("stranger", "none")):
        cluster.run(f"kubectl run {name} --image=duka-kube:1.0 --labels=role={label} --command -- sleep 3600").check()
    cluster.run("kubectl wait --for=condition=ready pod/customer pod/stranger --timeout=60s").check()
    return cluster


def ask(shop, who, url, *header):
    words = " ".join(f"'{w}'" for w in (url, *header))
    return shop.run(f"kubectl exec {who} -- python -c '{ASK}' {words}")


def test_one_name_for_all(shop):
    page = [ask(shop, "customer", "http://shop/").check().out for _ in range(12)]
    assert all("Duka Letu Mombasa" in p for p in page)
    assert len({p.split("served by ")[1] for p in page}) == 2, "the Service should use both pods"


def test_the_token(shop):
    token = base64.b64decode(shop.run("kubectl get secret shop -o jsonpath='{.data.DUKA_TOKEN}'").check().out).decode()
    assert len(token) >= 32
    assert "401" in ask(shop, "customer", "http://shop/api/orders").err
    ask(shop, "customer", "http://shop/api/orders", "Authorization", f"Bearer {token}").check()
    again = shop.run("bash deploy.sh", timeout=150).check()
    assert token not in again.out + again.err
    assert base64.b64decode(shop.run("kubectl get secret shop -o jsonpath='{.data.DUKA_TOKEN}'").out).decode() == token


def test_strangers_stay_outside(shop):
    assert "Duka" in ask(shop, "customer", "http://shop/").out
    assert ask(shop, "stranger", "http://shop/").code != 0


def test_kata_what_must_stay(cluster):
    for _ in range(2):
        cluster.run("kubectl delete pod writer --ignore-not-found && kubectl apply -f kata.yaml").check()
        cluster.run("kubectl wait --for=condition=ready pod/writer --timeout=60s").check()
    assert cluster.wait("[ $(kubectl logs writer | wc -l) = 2 ]", 15), cluster.run("kubectl logs writer").out
