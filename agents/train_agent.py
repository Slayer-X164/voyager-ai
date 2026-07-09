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


class TrainOutput(BaseModel):
    train_options: list[TravelOption] = Field(default_factory=list)


def train_agent(state: TripState) -> dict:
    """Recommend train options."""

    prompt = f"""
You are an expert train travel planner.

User Query:
{state.user_query}

Destination:
{state.destination}

Trip Duration:
{state.days} days

Budget:
{state.budget}

Instructions:

- Recommend up to 3 train options.
- Use realistic train names.
- Mention departure station.
- Mention destination station.
- Estimate ticket price.
- Estimate journey duration.

Return structured output only.
"""
    structured_llm = model.with_structured_output(
        TrainOutput,
        method="json_schema",
    )
    response = structured_llm.invoke(prompt)

    return {"train_options": response.train_options}
