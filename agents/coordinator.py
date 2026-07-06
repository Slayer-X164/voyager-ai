from graph.state import TripState, SubAgents
from langchain.chat_models import init_chat_model
from pydantic import BaseModel
from pprint import pprint
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model(
  model="openai/gpt-oss-120b",
  model_provider="groq"
)

class CoordinatorOutput(BaseModel):
  destination:str | None = None
  budget:str | None = None
  days:int | None = None
  currency_at_place: str | None = None

def coordinator_agent(state:TripState) -> TripState:
  """coordinator for multi-agent trip planner"""

  prompt = f"""
    you are a coordinator of a multi-agent trip planner.

    user query: {state.user_query}

    Extract the following from user query:
    - destination
    - budget
    - days
    - currency_at_place of that place (example: INR, JPY, EUR)

    Decide which subagent should run next.
    Available SubAgents:
    - TRAVEL
    - DESTINATION

  """

  structured_llm = model.with_structured_output(CoordinatorOutput)
  response = structured_llm.invoke(prompt)

  state.destination = response.destination
  state.budget = response.budget
  state.currency_at_place = response.currency_at_place
  state.days = response.days


  print("updated state from coordinator: ")
  pprint(state.model_dump)
  return state
