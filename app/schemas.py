from typing import List, Literal

from pydantic import BaseModel, Field


Priority = Literal["low", "medium", "high", "urgent"]
Category = Literal["plumbing", "electrical", "hvac", "appliance", "general"]


class TriageRequest(BaseModel):
    ticket_id: str = Field(min_length=1, max_length=64)
    property_id: str = Field(min_length=1, max_length=64)
    tenant_message: str = Field(min_length=5, max_length=2000)


class TriageResponse(BaseModel):
    ticket_id: str
    property_id: str
    priority: Priority
    category: Category
    risk_flags: List[str]
    draft_response: str
    requires_human_approval: bool = True
    source: Literal["ai", "fallback", "rule_override"] = "ai"
