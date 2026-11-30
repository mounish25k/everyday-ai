"""HTTP API for EverydayAI."""

import logging

from fastapi import FastAPI, HTTPException

from app.schemas import GroceryPlanRequest, GroceryPlanResponse
from app.services.grocery import generate_grocery_plan

logger = logging.getLogger(__name__)
app = FastAPI(
    title="EverydayAI API",
    description="An early prototype for practical, user-controlled AI assistants.",
    version="0.1.0",
)


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    """Return basic service health without calling an external provider."""
    return {"status": "ok"}


@app.post(
    "/api/grocery/suggest",
    response_model=GroceryPlanResponse,
    tags=["grocery"],
)
async def suggest_grocery_plan(request: GroceryPlanRequest) -> GroceryPlanResponse:
    """Generate a meal and grocery plan from user-supplied constraints."""
    try:
        plan, model = await generate_grocery_plan(request)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:  # Provider exceptions are intentionally not exposed to clients.
        logger.exception("Grocery plan generation failed")
        raise HTTPException(
            status_code=502,
            detail="The AI provider request failed. Check service configuration and try again.",
        ) from exc
    return GroceryPlanResponse(plan_markdown=plan, model=model)
