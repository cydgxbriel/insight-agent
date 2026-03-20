from typing import TypedDict

class AgentLog(TypedDict):
    agent: str
    action: str
    result: str

class InsightState(TypedDict, total=False):
    query: str
    research_results: list[dict]
    analysis: str
    report: str
    logs: list[AgentLog]
    next_agent: str
    iteration: int
