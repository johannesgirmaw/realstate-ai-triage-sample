# Real Estate AI Triage Sample

Small, sanitized FastAPI sample that demonstrates an AI-assisted real-estate operations workflow with validation, retries, fallback, logging, and tests.

## Workflow

- Endpoint: `POST /triage`
- Input: `ticket_id`, `property_id`, `tenant_message`
- Output: `priority`, `category`, `risk_flags`, `draft_response`, `requires_human_approval`
- Safety guardrail: urgent keyword override (`gas leak`, `fire`, `flood`)
- Human-in-the-loop: always returns `requires_human_approval=true`

## What to Run

Use these commands to reproduce 

1. Setup environment:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

1. Run tests (proof of validation + reliability paths):

```bash
pytest -q
```

1. Start API server:

```bash
uvicorn app.main:app --reload --port 8004
```

1. In a second terminal, verify health:

```bash
curl -s "http://127.0.0.1:8004/health"
```

1. In a second terminal, verify triage output:

```bash
curl -s -X POST "http://127.0.0.1:8004/triage" \
  -H "Content-Type: application/json" \
  -d '{"ticket_id":"T-003","property_id":"PROP-102","tenant_message":"Possible gas leak smell near stove."}' | python3 -m json.tool
```

Expected: JSON containing `priority`, `category`, `risk_flags`, `draft_response`, and `requires_human_approval=true`.

## Review Links / Pointers

### Runtime endpoints

- Health endpoint: [http://127.0.0.1:8004/health](http://127.0.0.1:8004/health)
- Triage endpoint (POST): [http://127.0.0.1:8004/triage](http://127.0.0.1:8004/triage)
- Swagger docs: [http://127.0.0.1:8004/docs](http://127.0.0.1:8004/docs)
- ReDoc docs: [http://127.0.0.1:8004/redoc](http://127.0.0.1:8004/redoc)

### Code files client asked to verify

- Validation schemas: `[app/schemas.py](app/schemas.py)`
- Triage orchestration: `[app/triage_service.py](app/triage_service.py)`
- AI wrapper (retry/timeout/fallback): `[app/ai_client.py](app/ai_client.py)`
- Rule overrides (`gas leak`, `fire`, `flood`): `[app/rules.py](app/rules.py)`
- Logging configuration and usage: `[app/logger.py](app/logger.py)`, `[app/main.py](app/main.py)`
- Tests folder: `[tests/](tests/)`
- Sample sanitized data: `[sample_data/tickets.json](sample_data/tickets.json)`
- Env placeholders only: `[.env.example](.env.example)`

## What this sample demonstrates

- Schema validation at API boundary (`app/schemas.py`)
- Rule-based risk and priority override (`app/rules.py`)
- AI wrapper with retry/timeout and fallback path (`app/ai_client.py`, `app/triage_service.py`)
- Structured JSON logging with request correlation fields (`app/logger.py`, `app/main.py`)
- Integration and unit tests (`tests/`)

## Logging/Error handling pointers

- Logging setup: `app/logger.py`
- Success/error endpoint logs: `app/main.py`
- AI failure fallback handling: `app/triage_service.py`
- Timeout/retry behavior: `app/ai_client.py`
- Strict payload validation: `app/schemas.py`

## Tests the client can inspect

- Rules tests: `tests/test_triage_rules.py`
- Fallback/retry tests: `tests/test_ai_fallback.py`
- API integration tests: `tests/test_triage_api.py`

Exact test command:

```bash
pytest -q
```

## Authorship breakdown (for reviewer)

- Personally wrote: all files in `app/`, `tests/`, `sample_data/`, `.env.example`, and `README.md` in this sample.
- Adapted/generated: no client/private code used; coding assistant support limited to drafting/refactoring suggestions.

## Trial tooling and access confirmation

- Trial can be completed using developer-owned local environment and developer-owned coding-agent tooling.
- No production credentials required.
- No shared personal logins required.
- Works with sanitized data only.

## Security and data-handling assumptions

- Uses sanitized sample ticket data only (`sample_data/tickets.json`)
- No production credentials required
- `.env.example` contains placeholders only
- API logs store an excerpt, not full unbounded free-text

## Authorship note template

Use this section when sharing with reviewer/client:

- Personally authored: all files in `app/`, `tests/`, `README.md`, and sample data for this repo.
- Adapted/generated: none required for runtime behavior; AI assistant can be used for drafting or refactoring suggestions only.

## What not to expose to contractors

- Production credentials and API keys
- Production tenant PII and raw communications
- Production deployment permissions
- Shared personal logins (email, PMS, finance, CRM)

