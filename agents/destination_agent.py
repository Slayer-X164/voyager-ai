from graph.state import TripState, SubAgents
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from pprint import pprint
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.messages import HumanMessage

load_dotenv()

tavily_client = TavilyClient()

model = init_chat_model(
    model="openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.2,
)


class DestinationOutput(BaseModel):
    cities: list[str] = Field(default_factory=list)
    places_to_visit: list[str] = Field(default_factory=list)
    hotels_to_stay: list[str] = Field(default_factory=list)
    food_places_to_eat: list[str] = Field(default_factory=list)

@tool
def web_search(query: str):
    """web search tool for uptodate information"""
    response = tavily_client.search(query)
    return response


destination_agent_llm = create_agent(
    model=model,
    tools=[web_search],
    system_prompt="""
You are an expert destination planning agent.

Responsibilities:
- Recommend at most 3 cities.
- Recommend at most 3 tourist attractions.
- Recommend at most 3 hotels.
- Recommend at most 3 restaurants.

Use the web_search tool ONLY when current or real-time information is required
(e.g. newly opened places, temporary closures, seasonal events).
Otherwise rely on your existing knowledge.

Return ONLY valid JSON.

Every array must contain ONLY strings.

DO NOT return objects.

Example:

{
    "cities": [
        "Tokyo",
        "Kyoto"
    ],
    "places_to_visit": [
        "Shibuya Crossing",
        "Senso-ji Temple",
        "Tokyo Tower"
    ],
    "hotels_to_stay": [
        "Hotel Gracery Shinjuku",
        "Park Hotel Tokyo",
        "Mitsui Garden Hotel Kyoto"
    ],
    "food_places_to_eat": [
        "Ichiran Ramen",
        "Sushi Dai",
        "Zuma"
    ]
}

Do not include descriptions.
Do not include cuisine.
Do not include price ranges.
Do not include explanations.
Do not wrap the JSON in markdown.
"""
)


def destination_agent(state: TripState) -> TripState:
    """destination agent to decide what to visit, where to stay and options of food places"""

    result = destination_agent_llm.invoke({"messages":
      [HumanMessage(content=f"""Destination: {state.destination}, Budget: {state.budget}, Days: {state.days}""")]
    })
    parsed = DestinationOutput.model_validate_json(result["messages"][-1].content)

    return {
        "cities": parsed.cities,
        "places_to_visit": parsed.places_to_visit,
        "hotels_to_stay": parsed.hotels_to_stay,
        "food_places_to_eat": parsed.food_places_to_eat,
    }
