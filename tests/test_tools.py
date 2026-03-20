from unittest.mock import patch, MagicMock
from tools.search import web_search
from tools.analysis import analyze_text

@patch("tools.search.TavilyClient")
def test_web_search_returns_results(mock_tavily_cls):
    mock_client = MagicMock()
    mock_client.search.return_value = {
        "results": [
            {"title": "LangGraph docs", "url": "https://example.com", "content": "LangGraph is..."}
        ]
    }
    mock_tavily_cls.return_value = mock_client
    results = web_search("LangGraph framework", max_results=3)
    assert len(results) == 1
    assert "title" in results[0]
    assert "content" in results[0]
    assert "url" in results[0]

@patch("tools.analysis.ChatOpenAI")
def test_analyze_text_returns_analysis(mock_llm_cls):
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(content="## Key Findings\n- Finding 1\n- Finding 2")
    mock_llm_cls.return_value = mock_llm
    result = analyze_text(
        texts=["LangGraph is a framework.", "CrewAI is another framework."],
        instruction="Compare these frameworks",
    )
    assert isinstance(result, str)
    assert len(result) > 0
