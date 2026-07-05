import pytest
from app import app


@pytest.fixture
def client():
    app.testing = True
    return app.test_client()


def test_get_inventory(client):
    res = client.get("/inventory")
    assert res.status_code == 200


def test_get_single_product(client):
    res = client.get("/inventory/1")
    assert res.status_code in [200, 404]


def test_add_product(client):
    res = client.post("/inventory", json={
        "barcode": "123456",
        "price": 10,
        "quantity": 5
    })
    assert res.status_code == 201


def test_update_product(client):
    res = client.patch("/inventory/1", json={
        "price": 99
    })
    assert res.status_code in [200, 404]


def test_delete_product(client):
    res = client.delete("/inventory/1")
    assert res.status_code in [200, 404]