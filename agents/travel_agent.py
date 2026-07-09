from graph.state import TripState, TravelModes
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
model = init_chat_model(
    model="openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0,
)


class TravelOutput(BaseModel):
    travel_modes: list[TravelModes] = Field(default_factory=list)


def travel_agent(state: TripState) -> dict:
    """travel agent to decide travel mode"""

    prompt = f"""
You are an expert travel planner.

User Query:
{state.user_query}

Destination:
{state.destination}

Available travel modes:

- FLIGHT
- TRAIN
- CAB

Instructions:

1. Decide every travel mode required for the trip.
2. Return one or more travel modes.
3. Use only the available travel modes.
"""

    structured_llm = model.with_structured_output(
        TravelOutput,
        method="json_schema",
    )
    repsonse = structured_llm.invoke(prompt)

    return {"travel_modes": repsonse.travel_modes}
