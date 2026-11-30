# Architecture: EverydayAI

## Current scope

The current vertical slice is a stateless grocery-planning HTTP API. The repository is not yet a production application and does not yet include a frontend, persistent user accounts, finance integrations, or smart-home device control.

## Request flow

1. A client submits a `GroceryPlanRequest` to `POST /api/grocery/suggest`.
2. FastAPI validates the payload with Pydantic.
3. The route calls the grocery service.
4. The service reads `ANTHROPIC_API_KEY` and `ANTHROPIC_MODEL` from the process environment.
5. The service sends the request constraints to Anthropic Messages API.
6. Text output is returned as `GroceryPlanResponse`. The request is not written to an application database.

## Components

- `app/main.py`: HTTP routes, API response mapping, and provider error handling.
- `app/schemas.py`: Input and output validation.
- `app/services/grocery.py`: Provider-specific prompt construction and Claude API call.
- `tests/test_main.py`: Request validation and API behavior tests.
- `.github/workflows/ci.yml`: Lint and test checks on pushes and pull requests.

## Configuration

The application requires two environment variables:

- `ANTHROPIC_API_KEY`: API key from the developer's Anthropic account.
- `ANTHROPIC_MODEL`: A model identifier currently enabled for that account.

Claude plan access and Claude Console API usage are separate products. This prototype requires a Console API key. As of November 2026, eligible Claude Ultra plans include up to $200 in monthly Claude Platform API credits, but the subscriber must link a Console organization to claim them. Check the current billing settings before relying on credits; usage beyond available credits may require purchased credits or be billed separately.

## Privacy boundaries

The API does not intentionally persist request bodies. However, the request is transmitted to Anthropic for inference. Do not include sensitive personal, financial, medical, or account information. Before adding persistence, analytics, or external integrations, define data retention, deletion, encryption, consent, and access-control requirements.

## Planned architecture decisions

### Personal finance

The initial research phase should use user-uploaded sample CSV files or synthetic data, not bank credentials. A production design would require explicit authorization, least-privilege access, encryption, auditability, retention controls, and threat modeling.

### Smart home

Prototype with a local test environment or Home Assistant development instance. Require explicit per-device permissions and user confirmation for potentially disruptive actions such as unlocking doors, changing security settings, or disabling alarms.

### AI output

Treat model output as untrusted content. Validate structured output before using it in automation, clearly label estimates, and keep consequential actions under user control.
