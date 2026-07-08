from pydantic import BaseModel, Field
from typing import TypedDict
from enum import Enum

class SubAgents(str, Enum):
  TRAVEL= "travel_agent"
  DESTINATION= "destination_agent"

class TravelModes(str, Enum):
  FLIGHT = "flight_agent"
  TRAIN = "train_agent"
  CAB = "cab_agent"

class TravelOption(BaseModel):
  mode: TravelModes
  provider: str | None = None
  from_where: str | None = None
  to_where: str | None = None
  price: float | None = None
  duration: str | None = None

class AllTravelOptions(BaseModel):
    flight_options: list[TravelOption] = Field(default_factory=list)
    train_options: list[TravelOption] = Field(default_factory=list)
    cab_options: list[TravelOption] = Field(default_factory=list)

class TripState(BaseModel):
    user_query: str

    # Coordinator
    destination: str | None = None
    budget: str | None = None
    currency_at_place: str | None = None
    days: int | None = None

    # Travel Agent
    travel_modes: list[TravelModes] = Field(default_factory=list)

    flight_options: list[TravelOption] = Field(default_factory=list)
    train_options: list[TravelOption] = Field(default_factory=list)
    cab_options: list[TravelOption] = Field(default_factory=list)


    #travel Aggregator
    all_travel_options: AllTravelOptions | None = None
    summary: str | None = None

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
    summary: str | None = None



