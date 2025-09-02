from fastapi.testclient import TestClient
from interfaces.api.main import app


client = TestClient(app)


def test_orchestrate_stub_flow():
    payload = {"query": "What should I grow next month?", "context": {"season": "rabi"}}
    r = client.post("/orchestrate", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "summary" in data
    assert any("crop_selector_agent" in step for step in data.get("steps", [])) or data.get("details")


