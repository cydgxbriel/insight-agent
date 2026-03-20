from unittest.mock import patch, MagicMock
from agents.researcher import research
from agents.analyst import analyze
from agents.writer import write_report
from graph.state import InsightState

@patch("agents.researcher.web_search")
def test_researcher_returns_results_and_log(mock_search):
    mock_search.return_value = [{"title": "Result 1", "url": "https://example.com", "content": "Content 1"}]
    state: InsightState = {"query": "Compare LangGraph vs CrewAI", "logs": []}
    result = research(state)
    assert "research_results" in result
    assert len(result["research_results"]) > 0
    assert len(result["logs"]) > 0
    assert result["logs"][0]["agent"] == "researcher"

@patch("agents.analyst.analyze_text")
def test_analyst_returns_analysis_and_log(mock_analyze):
    mock_analyze.return_value = "## Comparison\n- LangGraph is better at X"
    state: InsightState = {"query": "Compare LangGraph vs CrewAI", "research_results": [{"title": "T", "url": "U", "content": "C"}], "logs": []}
    result = analyze(state)
    assert "analysis" in result
    assert len(result["analysis"]) > 0
    assert result["logs"][0]["agent"] == "analyst"

@patch("agents.writer.ChatOpenAI")
def test_writer_returns_report_and_log(mock_llm_cls):
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(content="# Report\n## Summary\nLangGraph vs CrewAI analysis...")
    mock_llm_cls.return_value = mock_llm
    state: InsightState = {"query": "Compare LangGraph vs CrewAI", "analysis": "LangGraph is better at X, CrewAI at Y", "research_results": [{"title": "T", "url": "U", "content": "C"}], "logs": []}
    result = write_report(state)
    assert "report" in result
    assert len(result["report"]) > 0
    assert result["logs"][0]["agent"] == "writer"
