from langgraph.graph import START, END, StateGraph
from graph.state import TripState, SubAgents, TravelModes
from agents.coordinator import coordinator_agent
from agents.destination_agent import destination_agent
from agents.travel_agent import travel_agent
from agents.finance_agent import finance_agent
from agents.train_agent import train_agent
from agents.cab_agent import cab_agent
from agents.flight_agent import flight_agent
from agents.travel_aggregator import travel_aggregator

workflow = StateGraph(TripState)

workflow.add_node("coordinator_agent", coordinator_agent)
workflow.add_node("destination_agent", destination_agent)
workflow.add_node("finance_agent", finance_agent)
workflow.add_node("flight_agent", flight_agent)
workflow.add_node("cab_agent", cab_agent)
workflow.add_node("train_agent", train_agent)
workflow.add_node("travel_aggregator", travel_aggregator)


def routing_function(state: TripState):
    return state.travel_modes


workflow.add_edge(START, "coordinator_agent")
workflow.add_edge("coordinator_agent", "destination_agent")
workflow.add_edge("coordinator_agent", "flight_agent")
workflow.add_edge("coordinator_agent", "cab_agent")
workflow.add_edge("coordinator_agent", "train_agent")

workflow.add_edge("flight_agent", "travel_aggregator")
workflow.add_edge("cab_agent", "travel_aggregator")
workflow.add_edge("train_agent", "travel_aggregator")

workflow.add_edge("destination_agent", "finance_agent")
workflow.add_edge("travel_aggregator", "finance_agent")

workflow.add_edge("finance_agent", END)


graph = workflow.compile()

image_bytes = graph.get_graph().draw_mermaid_png()

with open("graph_diagram.png", "wb") as f:
    f.write(image_bytes)
