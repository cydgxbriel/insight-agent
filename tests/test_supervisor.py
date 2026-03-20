from graph.supervisor import route_next

def test_route_to_researcher_when_no_research():
    state = {"query": "test", "iteration": 0}
    result = route_next(state)
    assert result["next_agent"] == "researcher"

def test_route_to_analyst_when_has_research():
    state = {"query": "test", "research_results": [{"content": "data"}], "iteration": 1}
    result = route_next(state)
    assert result["next_agent"] == "analyst"

def test_route_to_writer_when_has_analysis():
    state = {"query": "test", "research_results": [{"content": "data"}], "analysis": "some analysis", "iteration": 2}
    result = route_next(state)
    assert result["next_agent"] == "writer"

def test_route_to_end_when_has_report():
    state = {"query": "test", "report": "final report", "iteration": 3}
    result = route_next(state)
    assert result["next_agent"] == "end"
