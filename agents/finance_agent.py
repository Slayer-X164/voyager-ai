from graph.state import TripState
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
model = init_chat_model(
    model="openai/gpt-oss-20b",
    model_provider="groq",
    temperature=0,
)


class FinanceOutput(BaseModel):
    type_of_payment_mode_valid: list[str] = Field(default_factory=list)
    estimated_food_cost: int
    estimated_transport_cost: int
    estimated_total_trip_cost: int


structured_llm = model.with_structured_output(
    FinanceOutput,
    method="json_schema",
)


def finance_agent(state: TripState):
    """Estimate total trip expenses based on destination and travel information."""

    prompt = f"""
You are an expert travel finance planner.

Estimate realistic costs using ALL available information.

Trip Details:
- Destination: {state.destination}
- Budget: {state.budget}
- Duration: {state.days} days

Hotels Suggested:
{state.hotels_to_stay}

Restaurants Suggested:
{state.food_places_to_eat}

Places To Visit:
{state.places_to_visit}

Flight Information:
{state.flight_options}

Train Information:
{state.train_options}

Cab Information:
{state.cab_options}

Instructions:
- Use suggested hotels to estimate accommodation cost.
- Use suggested restaurants to estimate food cost.
- Use flight/train information when available.
- Estimate local transport costs.
- Recommend all commonly accepted payment methods.
- Keep estimates realistic for the destination.

Return:
- Valid payment methods
- Estimated food cost
- Estimated transport cost
- Estimated total trip cost
"""

    response = structured_llm.invoke(prompt)

    return {
        "type_of_payment_mode_valid": response.type_of_payment_mode_valid,
        "estimated_food_cost": response.estimated_food_cost,
        "estimated_transport_cost": response.estimated_transport_cost,
        "estimated_total_trip_cost": response.estimated_total_trip_cost,
    }
