import logging
from typing import Dict

from app.ai_client import AIClient, AIClientError, fallback_result
from app.rules import extract_risk_flags, forced_urgent
from app.schemas import TriageRequest, TriageResponse

logger = logging.getLogger(__name__)


class TriageService:
    def __init__(self, ai_client: AIClient | None = None):
        self.ai_client = ai_client or AIClient()

    async def triage(self, request: TriageRequest, request_id: str) -> TriageResponse:
        base_risk_flags = extract_risk_flags(request.tenant_message)

        source = "ai"
        try:
            ai_result: Dict[str, object] = await self.ai_client.classify_and_draft(request.tenant_message)
        except AIClientError:
            ai_result = fallback_result()
            source = "fallback"
            logger.warning(
                "ai_call_failed_fallback_used",
                extra={
                    "request_id": request_id,
                    "ticket_id": request.ticket_id,
                    "property_id": request.property_id,
                    "outcome": "fallback",
                },
            )

        priority = str(ai_result.get("priority", "medium"))
        if forced_urgent(request.tenant_message):
            priority = "urgent"
            source = "rule_override"

        merged_flags = sorted(set(base_risk_flags + list(ai_result.get("risk_flags", []))))

        return TriageResponse(
            ticket_id=request.ticket_id,
            property_id=request.property_id,
            priority=priority,  # type: ignore[arg-type]
            category=str(ai_result.get("category", "general")),  # type: ignore[arg-type]
            risk_flags=merged_flags,
            draft_response=str(ai_result.get("draft_response", "Our team will review this shortly.")),
            requires_human_approval=True,
            source=source,  # type: ignore[arg-type]
        )
