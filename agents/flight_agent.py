from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field

from graph.state import TripState, TravelOption
from dotenv import load_dotenv

load_dotenv()
model = init_chat_model(
    model="openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.1,
)


class FlightOutput(BaseModel):
    flight_options: list[TravelOption] = Field(default_factory=list)


def flight_agent(state: TripState) -> dict:
    """Recommend flight options."""

    prompt = f"""
You are an expert flight booking assistant.

User Query:
{state.user_query}

Destination:
{state.destination}

Trip Duration:
{state.days} days

Budget:
{state.budget}

Instructions:

- Recommend up to 3 suitable flight options.
- Use real airlines .
- Estimate reasonable prices.
- Estimate travel duration.
- Mention departure city if it can be inferred.
- Mention till where the flight is.
- If the user's city is unknown, assume the journey starts from the nearest major airport.

Return structured output only.
"""
    structured_llm = model.with_structured_output(
        FlightOutput,
        method="json_schema",
    )
    response = structured_llm.invoke(prompt)

    return {"flight_options": response.flight_options}
