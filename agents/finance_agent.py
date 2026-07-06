from graph.state import TripState


def finance_agent(state: TripState) -> TripState:
    """finance agent to analyse trip expenses"""
    return {
        "type_of_payment_mode_valid": state.type_of_payment_mode_valid,
        "estimated_food_cost": state.estimated_food_cost,
        "estimated_transport_cost": state.estimated_transport_cost,
        "estimated_total_trip_cost": state.estimated_total_trip_cost,
    }
