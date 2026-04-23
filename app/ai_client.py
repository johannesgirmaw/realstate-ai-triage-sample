import asyncio
from typing import Dict

from tenacity import retry, stop_after_attempt, wait_fixed

from app.config import settings


class AIClientError(Exception):
    pass


class AIClient:
    @retry(stop=stop_after_attempt(settings.ai_retry_attempts), wait=wait_fixed(0.2), reraise=True)
    async def classify_and_draft(self, tenant_message: str) -> Dict[str, object]:
        try:
            return await asyncio.wait_for(
                self._simulate_model_call(tenant_message),
                timeout=settings.ai_timeout_seconds,
            )
        except asyncio.TimeoutError as exc:
            raise AIClientError("AI request timed out") from exc
        except Exception as exc:
            raise AIClientError("AI request failed") from exc

    async def _simulate_model_call(self, tenant_message: str) -> Dict[str, object]:
        text = tenant_message.lower()
        category = "general"
        priority = "medium"
        flags = []

        if "sink" in text or "pipe" in text or "leak" in text:
            category = "plumbing"
        elif "outlet" in text or "power" in text or "electric" in text:
            category = "electrical"
        elif "heat" in text or "ac" in text or "hvac" in text:
            category = "hvac"
        elif "fridge" in text or "stove" in text or "appliance" in text:
            category = "appliance"

        if "urgent" in text or "asap" in text:
            priority = "high"

        if "water" in text or "flood" in text:
            flags.append("water_damage")

        return {
            "priority": priority,
            "category": category,
            "risk_flags": flags,
            "draft_response": "Thanks for reporting this issue. Our team will review and follow up shortly.",
        }


def fallback_result() -> Dict[str, object]:
    return {
        "priority": "medium",
        "category": "general",
        "risk_flags": [],
        "draft_response": "Thanks for your message. Our operations team will review this and respond soon.",
    }
