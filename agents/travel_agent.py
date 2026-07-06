from graph.state import TripState


def travel_agent(state: TripState) -> TripState:
    """travel agent to decide travel mode"""
    return {"flight": state.flight, "train": state.train}
