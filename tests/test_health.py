from fastapi.testclient import TestClient

from rag.api.main import app

client = TestClient(app)


def test_healthz_ok():
    r = client.get("/healthz")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["app"] == "rag-platform"


def test_readyz_ok():
    r = client.get("/readyz")
    assert r.status_code == 200
