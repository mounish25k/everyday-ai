"""Tests for the EverydayAI HTTP API."""

from fastapi.testclient import TestClient

import app.main as main_module

client = TestClient(main_module.app)


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_grocery_suggestion_returns_generated_plan(monkeypatch) -> None:
    async def fake_generate_grocery_plan(request):
        assert request.household_size == 2
        return ("## Grocery plan\n- Spinach\n- Eggs", "test-model")

    monkeypatch.setattr(main_module, "generate_grocery_plan", fake_generate_grocery_plan)
    response = client.post(
        "/api/grocery/suggest",
        json={
            "household_size": 2,
            "days": 3,
            "ingredients_on_hand": ["spinach"],
            "currency": "USD",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "plan_markdown": "## Grocery plan\n- Spinach\n- Eggs",
        "model": "test-model",
    }


def test_grocery_suggestion_rejects_invalid_household_size() -> None:
    response = client.post("/api/grocery/suggest", json={"household_size": 0})
    assert response.status_code == 422


def test_missing_ai_configuration_returns_service_unavailable(monkeypatch) -> None:
    async def missing_configuration(_request):
        raise RuntimeError("Set ANTHROPIC_API_KEY and ANTHROPIC_MODEL before requesting a plan.")

    monkeypatch.setattr(main_module, "generate_grocery_plan", missing_configuration)
    response = client.post("/api/grocery/suggest", json={"household_size": 1})

    assert response.status_code == 503


def test_grocery_suggestion_rejects_invalid_currency_code() -> None:
    response = client.post(
        "/api/grocery/suggest",
        json={"household_size": 1, "currency": "usd"},
    )
    assert response.status_code == 422
