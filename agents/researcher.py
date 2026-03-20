from tools.search import web_search

def research(state: dict) -> dict:
    query = state["query"]
    results = web_search(query, max_results=5)
    log = {"agent": "researcher", "action": f"Web search: '{query}'", "result": f"Found {len(results)} results"}
    return {"research_results": results, "logs": state.get("logs", []) + [log]}
