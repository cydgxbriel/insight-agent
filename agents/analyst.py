from tools.analysis import analyze_text

def analyze(state: dict) -> dict:
    results = state.get("research_results", [])
    query = state["query"]
    texts = [r["content"] for r in results if r.get("content")]
    analysis = analyze_text(texts, instruction=f"Based on this research, analyze: {query}")
    log = {"agent": "analyst", "action": f"Analyzing {len(texts)} sources", "result": f"Generated analysis ({len(analysis)} chars)"}
    return {"analysis": analysis, "logs": state.get("logs", []) + [log]}
