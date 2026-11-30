"""Claude integration for the first EverydayAI use case."""

import os

from anthropic import AsyncAnthropic

from app.schemas import GroceryPlanRequest


async def generate_grocery_plan(request: GroceryPlanRequest) -> tuple[str, str]:
    """Generate a grocery plan without persisting the request.

    API credentials and the model identifier are read from environment variables.
    The caller is responsible for handling provider errors safely.
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    model = os.getenv("ANTHROPIC_MODEL")
    if not api_key or not model:
        raise RuntimeError(
            "Set ANTHROPIC_API_KEY and ANTHROPIC_MODEL before requesting a plan."
        )

    client = AsyncAnthropic(api_key=api_key)
    prompt = f"""Create a practical grocery and meal plan using these constraints:
- Household size: {request.household_size}
- Number of days: {request.days}
- Dietary preferences: {', '.join(request.dietary_preferences) or 'None specified'}
- Ingredients already available: {', '.join(request.ingredients_on_hand) or 'Not specified'}
- Ingredients or foods to avoid: {', '.join(request.avoid) or 'None specified'}
- Total grocery budget: {request.budget if request.budget is not None else 'Not specified'} {request.currency}

Return:
1. A concise day-by-day meal outline.
2. A consolidated grocery list grouped by category, with approximate quantities.
3. Practical substitutions and ways to use ingredients already available.
4. Assumptions and a reminder to verify prices, availability, and allergens.

Do not claim exact store prices or guarantee nutritional suitability. Clearly state when information is estimated."""

    response = await client.messages.create(
        model=model,
        max_tokens=1400,
        system=(
            "You are a careful household planning assistant. Be practical, transparent "
            "about estimates, and never invent exact prices or medical nutrition advice."
        ),
        messages=[{"role": "user", "content": prompt}],
    )

    text_blocks = [block.text for block in response.content if getattr(block, "type", None) == "text"]
    plan = "
".join(text_blocks).strip()
    if not plan:
        raise RuntimeError("The AI provider returned an empty response.")
    return plan, response.model
