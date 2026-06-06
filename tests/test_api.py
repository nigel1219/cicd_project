from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_calc_add():
    resp = client.get("/calc/add", params={"a": 2, "b": 3})
    assert resp.status_code == 200
    assert resp.json()["result"] == 5


def test_calc_power():
    resp = client.get("/calc/power", params={"a": 2, "b": 3})
    assert resp.status_code == 200
    assert resp.json()["result"] == 8


def test_calc_unknown_op():
    resp = client.get("/calc/modulo", params={"a": 2, "b": 3})
    assert resp.status_code == 404


def test_calc_divide_by_zero():
    resp = client.get("/calc/divide", params={"a": 1, "b": 0})
    assert resp.status_code == 400
