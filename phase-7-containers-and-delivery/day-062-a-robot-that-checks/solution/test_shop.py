"""The shop's own tests. Run them with: python -m pytest"""

import pytest

import duka


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Asks the shop without a server. Every test gets an empty database, and the token is "test-token"."""
    monkeypatch.setenv("DUKA_DATA", str(tmp_path / "duka.db"))
    monkeypatch.setenv("DUKA_TOKEN", "test-token")
    duka.app.config["PREPARED"] = False
    return duka.app.test_client()


def test_the_home_page_has_the_products(client):
    assert "Unga 2kg" in client.get("/").text


def test_price_times_quantity(client):
    answer = client.post("/api/orders", json={"product_id": 1, "quantity": 2})
    assert answer.status_code == 201
    assert answer.json["total_kes"] == 320


@pytest.mark.parametrize("quantity", [0, -1, "2"])
def test_a_senseless_quantity_is_refused(client, quantity):
    assert client.post("/api/orders", json={"product_id": 1, "quantity": quantity}).status_code == 400


def test_an_unknown_product(client):
    assert client.post("/api/orders", json={"product_id": 999, "quantity": 1}).status_code == 404


def test_reading_orders_needs_the_token(client):
    assert client.get("/api/orders").status_code == 401
    assert client.get("/api/orders", headers={"Authorization": "Bearer wrong"}).status_code == 401
    assert client.get("/api/orders", headers={"Authorization": "Bearer test-token"}).status_code == 200
