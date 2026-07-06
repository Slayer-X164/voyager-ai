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
  destination:str
  budget:str
  days:int
  subagents_required: list[SubAgents]

def coordinator_agent(state:TripState) -> TripState:
  """coordinator for multi-agent trip planner"""

  prompt = f"""
    you are a coordinator of a multi-agent trip planner.

    user query: {state.user_query}

    Extract the following from user query:
    - destination
    - budget
    - days

    Decide which subagent should run next.
    Available SubAgents:
    - TRAVEL
    - DESTINATION
    - FINANCE
  """

  structured_llm = model.with_structured_output(CoordinatorOutput)
  response = structured_llm.invoke(prompt)

  state.destination = response.destination
  state.budget = response.budget
  state.days = response.days
  state.subagents_required = response.subagents_required

  print("updated state from coordinator: ")
  pprint(state.model_dump)
  return state
