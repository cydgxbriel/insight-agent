# InsightAgent — Multi-Agent Research Assistant

Multi-agent system built on LangGraph's supervisor pattern: a router delegates
to researcher, analyst and writer agents that turn a topic into a structured
markdown report with web sources.

## The problem it solves

Turning "research topic X" into a usable report is three different jobs —
searching, cross-checking, structuring — and a single-prompt LLM call does all
three poorly. InsightAgent splits them across specialized agents coordinated by
a supervisor, so each step has a focused prompt, its own tools, and an output
you can inspect in the UI's agent activity log.

## Architecture

```
                ┌────────────┐
           ┌───▶│ Researcher │───┐
           │    │  (Tavily)  │   │
           │    └────────────┘   │
┌──────────┴──┐                  ▼
│  Supervisor │◀─────────────────┤
│  (Router)   │                  │
└──────┬──┬───┘  ┌────────────┐  │
       │  └─────▶│  Analyst   │──┘
       │         │ (Compare)  │
       │         └────────────┘
       │
       │         ┌────────────┐
       └────────▶│   Writer   │──▶ Report
                 │ (Generate) │
                 └────────────┘
```

**Flow:** the supervisor routes tasks to specialized agents in sequence:
1. **Researcher** — searches the web using the Tavily API
2. **Analyst** — analyzes and compares the research findings
3. **Writer** — generates a structured markdown report

## Features

- Supervisor pattern with automatic routing
- Web research via Tavily API
- Structured analysis with comparisons
- Professional markdown report generation
- Agent activity logs visible in the UI

## Technical decisions

- **Supervisor pattern over a single ReAct loop** — routing is explicit and
  observable; each agent keeps a narrow prompt and toolset, so failures are
  diagnosable per stage instead of buried in one long trace.
- **Tavily instead of ad-hoc scraping** — structured search results with URLs,
  so reports cite their sources.
- **Deterministic tests, no API keys needed** — graph wiring, supervisor
  routing, agents and tools are covered by 4 pytest modules that run offline.

## Tech stack

- **Orchestration:** LangGraph ≥0.2 + LangChain ≥0.3 (supervisor pattern)
- **LLM:** OpenAI GPT-4o (langchain-openai ≥0.2)
- **Web search:** tavily-python ≥0.5
- **Frontend:** Streamlit ≥1.38 · **Tests:** pytest ≥8

## Run locally

```bash
git clone https://github.com/cydgxbriel/insight-agent.git && cd insight-agent
python -m venv venv && source venv/bin/activate && pip install -r requirements.txt
cp .env.example .env && streamlit run app.py    # add OPENAI_API_KEY and TAVILY_API_KEY first
```

## Tests

```bash
pytest    # 4 modules: agents, graph, supervisor, tools — no API keys required
```

## License

MIT
