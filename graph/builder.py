from langgraph.graph import START, END, StateGraph
from graph.state import TripState, SubAgents
from agents.coordinator import coordinator_agent
from agents.destination_agent import destination_agent
from agents.travel_agent import travel_agent
from agents.finance_agent import finance_agent
from agents.merge import merge_response
from langgraph.constants import Send
from IPython.display import Image, display

workflow = StateGraph(TripState)

workflow.add_node("coordinator_agent", coordinator_agent)
workflow.add_node("destination_agent", destination_agent)
workflow.add_node("travel_agent", travel_agent)
workflow.add_node("finance_agent", finance_agent)
workflow.add_node("merge_response", merge_response)


def routing_func(state: TripState):
    sends = []

    if SubAgents.DESTINATION in state.subagents_required:
        sends.append(Send("destination_agent", state))

    if SubAgents.TRAVEL in state.subagents_required:
        sends.append(Send("travel_agent", state))

    if SubAgents.FINANCE in state.subagents_required:
        sends.append(Send("finance_agent", state))

    return sends


workflow.add_edge(START, "coordinator_agent")

workflow.add_conditional_edges("coordinator_agent", routing_func)

workflow.add_edge(
    ["destination_agent", "travel_agent", "finance_agent"],
    "merge_response",
)

workflow.add_edge("merge_response", END)

graph = workflow.compile()


