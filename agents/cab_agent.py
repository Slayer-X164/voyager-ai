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


class CabOutput(BaseModel):
    cab_options: list[TravelOption] = Field(default_factory=list)


def cab_agent(state: TripState) -> TripState:
    """Recommend cab options."""

    prompt = f"""
You are an expert local transportation planner.

Destination:
{state.destination}

Trip Duration:
{state.days} days

User Query:
{state.user_query}

Instructions:

- Recommend up to 3 cab providers.
- Use realistic providers available at the destination.
- Estimate trip price.
- Estimate travel duration.
- Use airport to hotel or city-center routes when appropriate.

Return structured output only.
"""
    structured_llm = model.with_structured_output(
        CabOutput,
        method="json_schema",
    )
    response = structured_llm.invoke(prompt)

    return {"cab_options": response.cab_options}
