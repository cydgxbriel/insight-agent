from langgraph.graph import StateGraph, END
from graph.state import InsightState
from graph.supervisor import route_next, pick_next
from agents.researcher import research
from agents.analyst import analyze
from agents.writer import write_report

def build_graph():
    workflow = StateGraph(InsightState)
    workflow.add_node("supervisor", route_next)
    workflow.add_node("researcher", research)
    workflow.add_node("analyst", analyze)
    workflow.add_node("writer", write_report)
    workflow.set_entry_point("supervisor")
    workflow.add_conditional_edges(
        "supervisor", pick_next,
        {"researcher": "researcher", "analyst": "analyst", "writer": "writer", "end": END},
    )
    workflow.add_edge("researcher", "supervisor")
    workflow.add_edge("analyst", "supervisor")
    workflow.add_edge("writer", "supervisor")
    return workflow.compile()
