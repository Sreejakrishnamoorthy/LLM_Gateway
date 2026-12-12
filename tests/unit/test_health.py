from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["service"] == "LLM_Gateway"
    assert response.json()["status"] == "running"


def test_liveness():
    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "alive"}


def test_unknown_endpoint():
    response = client.get("/invalid")

    assert response.status_code == 404
