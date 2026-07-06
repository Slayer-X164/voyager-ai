from pydantic import BaseModel, Field
from enum import Enum

class SubAgents(str, Enum):
  TRAVEL= "travel_agent"
  DESTINATION= "destination_agent"
  FINANCE= "finance_agent"

class TripState(BaseModel):
    user_query: str

    # Coordinator
    destination: str | None = None
    budget: str | None = None
    days: int | None = None
    subagents_required: list[SubAgents] = Field(default_factory=list)

    # Travel
    flight: dict | None = None
    train: dict | None = None

    # Destination
    cities: list[str] = Field(default_factory=list)
    places_to_visit: list[str] = Field(default_factory=list)
    hotels_to_stay: list[str] = Field(default_factory=list)
    food_places_to_eat: list[str] = Field(default_factory=list)

    # Finance
    type_of_payment_mode_valid: list[str] = Field(default_factory=list)
    estimated_food_cost: int | None = None
    estimated_transport_cost: int | None = None
    estimated_total_trip_cost: int | None = None

    # Final
    final_response: str | None = None



