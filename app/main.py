import logging
import time
import uuid

from fastapi import FastAPI, HTTPException

from app.logger import setup_logging
from app.schemas import TriageRequest, TriageResponse
from app.triage_service import TriageService

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title="Real Estate AI Triage Sample")
triage_service = TriageService()


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


def _safe_message_excerpt(message: str, length: int = 120) -> str:
    return message[:length].replace("\n", " ").strip()


@app.post("/triage", response_model=TriageResponse)
async def triage(request: TriageRequest) -> TriageResponse:
    request_id = str(uuid.uuid4())
    started = time.perf_counter()
    try:
        response = await triage_service.triage(request, request_id=request_id)
    except Exception as exc:
        logger.exception(
            "triage_unhandled_error",
            extra={
                "request_id": request_id,
                "ticket_id": request.ticket_id,
                "property_id": request.property_id,
                "outcome": "error",
            },
        )
        raise HTTPException(status_code=500, detail="Internal triage error") from exc

    latency_ms = int((time.perf_counter() - started) * 1000)
    logger.info(
        "triage_completed",
        extra={
            "request_id": request_id,
            "ticket_id": request.ticket_id,
            "property_id": request.property_id,
            "latency_ms": latency_ms,
            "priority": response.priority,
            "outcome": response.source,
            "message_excerpt": _safe_message_excerpt(request.tenant_message),
        },
    )
    return response
