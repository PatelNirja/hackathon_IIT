from fastapi.testclient import TestClient
from interfaces.api.main import app


client = TestClient(app)


def test_health_live():
    r = client.get("/health/live")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


