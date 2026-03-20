# InsightAgent — Multi-Agent Research Assistant

A multi-agent system that researches topics, analyzes findings, and generates structured reports. Built with LangGraph's supervisor pattern.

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

**Flow:** Supervisor routes tasks to specialized agents in sequence:
1. **Researcher** — searches the web using Tavily API
2. **Analyst** — analyzes and compares the research findings
3. **Writer** — generates a structured markdown report

## Features
- Supervisor pattern with automatic routing
- Web research via Tavily API
- Structured analysis with comparisons
- Professional markdown report generation
- Agent activity logs visible in UI

## Tech Stack
- **Orchestration:** LangGraph (supervisor pattern)
- **LLM:** OpenAI GPT-4o
- **Web Search:** Tavily API
- **Frontend:** Streamlit

## Quick Start
```bash
git clone https://github.com/cydgxbriel/insight-agent.git
cd insight-agent
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env: add OPENAI_API_KEY and TAVILY_API_KEY
streamlit run app.py
```

## Demo
![InsightAgent Demo](demo.gif)

## License
MIT
