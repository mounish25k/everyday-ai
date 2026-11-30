# Contributing to EverydayAI

Thank you for considering a contribution. Thoughtful bug reports, documentation updates, tests, and focused pull requests are welcome.

## Before opening an issue

- Search existing issues to avoid duplicates.
- Describe the problem or proposed improvement clearly.
- Include reproducible steps and expected versus actual behavior for bugs.
- Remove credentials, financial details, personal information, and other sensitive data from logs and examples.

## Development setup

Use Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## Quality checks

Run these before submitting a pull request:

```bash
ruff check .
pytest
```

Add or update tests for behavior changes. Keep pull requests focused and explain the reasoning behind non-obvious decisions.

## Pull request checklist

- [ ] The change addresses one clearly described concern.
- [ ] Tests cover new or changed behavior.
- [ ] Documentation is updated where needed.
- [ ] No API keys, tokens, credentials, or personal data are included.
- [ ] AI-generated output and limitations are described accurately.

## Project direction

The project prioritizes user control, privacy, accessibility, testability, and transparent AI behavior. Large integrations should be discussed in an issue before implementation.
