import logging

from graph.state import TripState
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

model = init_chat_model(
  model="openai/gpt-oss-120b",
  model_provider="groq",
  temperature=0,
)

class CoordinatorOutput(BaseModel):
  destination: str | None = Field(
    default=None,
    description="Primary trip destination from the user's request, such as a city, state, or country."
  )
  budget: str | None = Field(
    default=None,
    description="Budget exactly as expressed by the user, including currency or units when provided."
  )
  days: int | None = Field(
    default=None,
    description="Trip duration in days. Convert weeks into days when the user gives a duration in weeks."
  )
  currency_at_place: str | None = Field(
    default=None,
    description="Local currency used at the destination, inferred from the destination when obvious."
  )


def _is_empty_extraction(response: CoordinatorOutput) -> bool:
  return (
    response.destination is None
    and response.budget is None
    and response.days is None
    and response.currency_at_place is None
  )


def _build_prompt(user_query: str, *, retry: bool = False) -> str:
  retry_instructions = ""
  if retry:
    retry_instructions = """
This is a retry because the previous extraction was empty or incomplete.
Read the user query carefully and extract every field that is reasonably inferable.
Do not leave fields null when the query clearly implies them.
"""

  return f"""
You are a coordinator for a production trip-planning system.

Your task is to extract structured trip metadata from the user's request.

User query:
{user_query}

Return values for these fields:
- destination
- budget
- days
- currency_at_place

Extraction rules:
- Use the exact destination the user asked for.
- Preserve the user's budget wording when possible.
- Convert durations like "a week" or "2 weeks" into a number of days.
- Infer the destination currency when it is obvious from the destination.
- Use null only when a value truly cannot be determined from the query.
- Return structured output only.

Examples:
- "trip to Japan for 2 weeks with a budget of 3000 USD" -> days=14, currency_at_place="JPY"
- "going to California for a week with budget of 2 lakh rupees" -> destination="California", days=7, budget="2 lakh rupees", currency_at_place="USD"

{retry_instructions}
"""


def coordinator_agent(state:TripState) -> dict:
  """coordinator for multi-agent trip planner"""

  structured_llm = model.with_structured_output(
    CoordinatorOutput,
    method="json_schema",
  )

  response = structured_llm.invoke(_build_prompt(state.user_query))

  if _is_empty_extraction(response):
    logger.warning("Coordinator returned empty extraction. Retrying with stricter prompt.")
    response = structured_llm.invoke(_build_prompt(state.user_query, retry=True))

  return {
    "destination": response.destination,
    "budget": response.budget,
    "days": response.days,
    "currency_at_place": response.currency_at_place,
  }
