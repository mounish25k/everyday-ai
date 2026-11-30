"""Validated API schemas for the grocery-planning prototype."""

from pydantic import BaseModel, Field


class GroceryPlanRequest(BaseModel):
    """User-provided constraints for a suggested meal and grocery plan."""

    household_size: int = Field(default=2, ge=1, le=12)
    days: int = Field(default=5, ge=1, le=14)
    dietary_preferences: list[str] = Field(default_factory=list, max_length=20)
    ingredients_on_hand: list[str] = Field(default_factory=list, max_length=100)
    avoid: list[str] = Field(default_factory=list, max_length=50)
    budget: float | None = Field(default=None, gt=0)
    currency: str = Field(default="USD", min_length=3, max_length=3)


class GroceryPlanResponse(BaseModel):
    """Generated plan returned to the caller."""

    plan_markdown: str
    model: str
