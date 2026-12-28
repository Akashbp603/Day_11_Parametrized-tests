import pytest


@pytest.mark.parametrize(
    "field, value, expected",
    [
        ("quantity", 0, 422),
        ("quantity", 1, 201),
        ("quantity", 100, 201),
        ("quantity", 101, 422),
        ("price", 0, 422),
        ("price", 1, 201),
        ("price", 100000, 201),
        ("price", 100001, 422),
        ("item", "", 422),
        ("item", "a", 201),
        ("item", "a" * 50, 201),
        ("item", "a" * 51, 422),
    ],
)
def test_boundaries(client, valid_order, field, value, expected):
    valid_order[field] = value
    assert client.post("/orders", json=valid_order).status_code == expected


def test_total_is_saved_correctly(client, valid_order):
    order_id = client.post("/orders", json=valid_order).json()["id"]
    assert client.get(f"/orders/{order_id}").json()["total"] == 30


def test_missing_order(client):
    assert client.get("/orders/999").status_code == 404


def test_request_id_header(client):
    assert "X-Request-ID" in client.get("/orders/999").headers