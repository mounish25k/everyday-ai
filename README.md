# EverydayAI

**Practical, privacy-conscious AI assistants for everyday life.**

EverydayAI is an early-stage open-source project exploring focused AI tools for everyday routines. The goal is to turn large-language-model capabilities into understandable, testable workflows that people can inspect and control.

> **Project status:** Early prototype. The grocery-planning API is the first vertical slice. Finance and smart-home capabilities are roadmap items, not implemented features.

## Project areas

| Area | Planned capabilities | Status |
|---|---|---|
| Grocery assistant | Meal planning, grocery suggestions, pantry-aware recommendations, budget-aware lists | Initial API prototype |
| Personal finance assistant | Expense categorization, recurring-payment awareness, budgeting summaries | Research / planned |
| Smart-home assistant | Natural-language routines, device integrations, energy-awareness | Research / planned |

## Design principles

- **User control:** AI suggestions are drafts; people make the final decisions.
- **Privacy by design:** The initial API does not persist submitted grocery requests.
- **Transparency:** Document limitations, data flows, and model use.
- **Small, testable components:** Keep provider integrations behind service boundaries.
- **Responsible scope:** No bank credentials, payment credentials, or home-device credentials should be submitted to the prototype.

## Current prototype: grocery planning API

The first endpoint accepts household size, planning period, dietary preferences, ingredients on hand, exclusions, and an optional budget. It asks Claude to produce a practical meal and grocery plan.

### Technology

- Python 3.11+
- FastAPI and Pydantic
- Anthropic Python SDK
- Pytest and HTTPX
- GitHub Actions

## Run locally

1. Clone the repository.
   ```bash
   git clone https://github.com/mounish25k/everyday-ai.git
   cd everyday-ai
   ```

2. Create and activate a virtual environment.
   ```bash
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   ```

3. Install the project and development tools.
   ```bash
   python -m pip install --upgrade pip
   pip install -e ".[dev]"
   ```

4. Configure the Anthropic API by setting the required environment variables in your shell or development environment. `.env.example` is a reference only; the application does not automatically load a `.env` file. Never commit API keys.
   ```bash
   # macOS/Linux
   export ANTHROPIC_API_KEY="your-api-key"
   export ANTHROPIC_MODEL="a-model-id-available-in-your-Anthropic-console"
   # Windows PowerShell
   $env:ANTHROPIC_API_KEY="your-api-key"
   $env:ANTHROPIC_MODEL="a-model-id-available-in-your-Anthropic-console"
   ```

5. Start the API.
   ```bash
   uvicorn app.main:app --reload
   ```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the interactive API documentation.

## Example request

```bash
curl -X POST http://127.0.0.1:8000/api/grocery/suggest \
  -H "Content-Type: application/json" \
  -d '{
    "household_size": 2,
    "days": 5,
    "dietary_preferences": ["high protein"],
    "ingredients_on_hand": ["spinach", "eggs", "rice"],
    "avoid": ["peanuts"],
    "budget": 85,
    "currency": "USD"
  }'
```

The response contains a Markdown plan and the model identifier returned by the provider.

## API

- `GET /health` — basic service health check.
- `POST /api/grocery/suggest` — generate a meal and grocery plan.

## Privacy and safety notes

- This prototype does not intentionally persist request contents.
- Requests are sent to Anthropic for model inference. Review the provider's current terms and data-handling documentation before using real personal information.
- Do not submit bank logins, account numbers, payment-card details, access tokens, or smart-home credentials.
- The planned finance module must use consent-based data import, data minimization, and security review before handling financial records.
- Model output can be inaccurate. Review quantities, allergens, dietary suitability, prices, and availability before acting.

## Roadmap

- [x] Establish project scope and first grocery API skeleton.
- [x] Add automated tests and continuous integration.
- [ ] Add structured meal and grocery-list output.
- [ ] Add pantry inventory with explicit user-controlled storage.
- [ ] Add a simple web client.
- [ ] Research privacy-preserving finance workflows (no bank connection in the initial release).
- [ ] Research Home Assistant integration in a separate, permission-scoped module.
- [ ] Publish architecture decisions and invite feedback.

## Contributing

Issues, documentation improvements, bug reports, and thoughtful pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Please do not include secrets or personal data in issues.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
