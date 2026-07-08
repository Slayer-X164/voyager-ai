from graph.state import TripState, AllTravelOptions


def travel_aggregator(state: TripState) -> dict:
    """Aggregate travel options from all travel sub-agents."""

    all_options = AllTravelOptions(
        flight_options=state.flight_options,
        train_options=state.train_options,
        cab_options=state.cab_options,
    )

    return {
        "all_travel_options": all_options
    }