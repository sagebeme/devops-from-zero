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
