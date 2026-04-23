from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_triage_success():
    payload = {
        "ticket_id": "T-001",
        "property_id": "PROP-99",
        "tenant_message": "There is a leak under the kitchen sink. Please fix ASAP.",
    }
    response = client.post("/triage", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["ticket_id"] == "T-001"
    assert body["requires_human_approval"] is True
    assert body["priority"] in {"high", "urgent", "medium"}


def test_triage_validation_error_for_missing_field():
    payload = {
        "ticket_id": "T-002",
        "tenant_message": "No property id in this payload",
    }
    response = client.post("/triage", json=payload)
    assert response.status_code == 422


def test_urgent_rule_override():
    payload = {
        "ticket_id": "T-003",
        "property_id": "PROP-14",
        "tenant_message": "There is a gas leak in my unit.",
    }
    response = client.post("/triage", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["priority"] == "urgent"
    assert body["requires_human_approval"] is True
