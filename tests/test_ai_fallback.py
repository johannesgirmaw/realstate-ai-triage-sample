import pytest

from app.ai_client import AIClient, AIClientError, fallback_result
from app.schemas import TriageRequest
from app.triage_service import TriageService


class TimeoutAIClient(AIClient):
    async def classify_and_draft(self, tenant_message: str):
        raise AIClientError("timeout")


class FlakyAIClient(AIClient):
    def __init__(self):
        self.calls = 0
        super().__init__()

    async def _simulate_model_call(self, tenant_message: str):
        self.calls += 1
        if self.calls == 1:
            raise RuntimeError("transient")
        return await super()._simulate_model_call(tenant_message)


@pytest.mark.asyncio
async def test_service_fallback_on_ai_error():
    service = TriageService(ai_client=TimeoutAIClient())
    request = TriageRequest(
        ticket_id="T-100",
        property_id="P-20",
        tenant_message="Need help with heater issue.",
    )
    result = await service.triage(request, request_id="req-1")
    assert result.source == "fallback"
    assert result.priority == "medium"
    assert result.requires_human_approval is True


@pytest.mark.asyncio
async def test_retry_attempts_for_transient_error():
    client = FlakyAIClient()
    response = await client.classify_and_draft("power outage in apartment")
    assert client.calls == 2
    assert response["category"] == "electrical"


def test_fallback_shape_is_safe():
    result = fallback_result()
    assert result["priority"] == "medium"
    assert result["category"] == "general"
    assert isinstance(result["risk_flags"], list)
