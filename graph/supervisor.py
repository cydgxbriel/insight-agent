def route_next(state: dict) -> dict:
    if state.get("report"):
        return {"next_agent": "end", "iteration": state.get("iteration", 0) + 1}
    if state.get("analysis"):
        return {"next_agent": "writer", "iteration": state.get("iteration", 0) + 1}
    if state.get("research_results"):
        return {"next_agent": "analyst", "iteration": state.get("iteration", 0) + 1}
    return {"next_agent": "researcher", "iteration": state.get("iteration", 0) + 1}

def pick_next(state: dict) -> str:
    return state.get("next_agent", "researcher")
