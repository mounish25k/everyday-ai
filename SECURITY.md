# Security Policy

## Supported versions

The project is in early development. Security fixes will be made against the latest default branch.

## Reporting a vulnerability

Please do not publish credentials, exploit details, or sensitive personal information in a public issue. Use GitHub's private vulnerability reporting feature for this repository when available. Include the affected component, impact, reproduction steps, and any suggested mitigation.

## Current data-handling boundaries

- The grocery prototype does not intentionally store request bodies.
- Grocery request contents are sent to Anthropic for inference.
- API keys must be supplied through environment variables or a secret manager.
- Never commit `.env` files, access tokens, bank credentials, payment-card details, or smart-home credentials.
- Finance and smart-home modules are roadmap topics and must not be treated as production-ready integrations.

Please review all AI-generated plans before relying on them.
