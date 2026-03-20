from langchain_openai import ChatOpenAI

def write_report(state: dict) -> dict:
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    sources = "\n".join(f"- [{r['title']}]({r['url']})" for r in state.get("research_results", []))
    prompt = (
        "You are a research report writer. Create a well-structured markdown report.\n\n"
        f"## Research Query\n{state['query']}\n\n"
        f"## Analysis\n{state.get('analysis', 'No analysis available.')}\n\n"
        f"## Sources\n{sources}\n\n"
        "Write a professional report with: Executive Summary, Key Findings, "
        "Detailed Analysis, Recommendations, and Sources. Use markdown formatting."
    )
    result = llm.invoke(prompt)
    log = {"agent": "writer", "action": "Generating final report", "result": f"Report generated ({len(result.content)} chars)"}
    return {"report": result.content, "logs": state.get("logs", []) + [log]}
