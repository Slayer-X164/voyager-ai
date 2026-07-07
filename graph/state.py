from pydantic import BaseModel, Field
from enum import Enum

class SubAgents(str, Enum):
  TRAVEL= "travel_agent"
  DESTINATION= "destination_agent"

class TravelModes(str, Enum):
  FLIGHT = "flight_agent"
  TRAIN = "train_agent"
  CAB = "cab_agent"

class TravelOption(BaseModel):
  mode: str | None = None
  provider: str | None = None
  price: float | None = None
  duration: str | None = None

class AllTravelOptions(BaseModel):
    flight_options: list[TravelOption] = []
    train_options: list[TravelOption] = []
    cab_options: list[TravelOption] = []

class TripState(BaseModel):
    user_query: str

    # Coordinator
    destination: str | None = None
    budget: str | None = None
    currency_at_place: str | None = None
    days: int | None = None

    # Travel Agent
    travel_modes: list[TravelModes] = []

    #flight agent
    flight_options: list[TravelOption] = []
    #train agent
    train_options: list[TravelOption] = []
    #cab agent
    cab_options: list[TravelOption] = []

    #travel Aggregator
    all_travel_options: AllTravelOptions | None = None
    summary: str | None = None

    # Destination
    cities: list[str] | None = None
    places_to_visit: list[str] | None = None
    hotels_to_stay: list[str] | None = None
    food_places_to_eat: list[str] | None = None

    # Finance
    type_of_payment_mode_valid: list[str] | None = None
    estimated_food_cost: int | None = None
    estimated_transport_cost: int | None = None
    estimated_total_trip_cost: int | None = None

    # Final
    final_response: str | None = None



