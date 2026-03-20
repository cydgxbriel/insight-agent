import streamlit as st
from dotenv import load_dotenv
from graph.builder import build_graph

load_dotenv()

st.set_page_config(page_title="InsightAgent", page_icon="🔍", layout="wide")
st.title("🔍 InsightAgent — Multi-Agent Research Assistant")
st.caption("Enter a research topic. A team of AI agents will research, analyze, and write a report.")

if "history" not in st.session_state:
    st.session_state.history = []

query = st.text_area(
    "Research query",
    placeholder="e.g., Compare LangGraph vs CrewAI vs AutoGen for building multi-agent systems",
    height=100,
)

if st.button("Run Research", type="primary") and query:
    graph = build_graph()

    progress = st.empty()
    log_container = st.container()

    with st.spinner("Agents are working..."):
        result = graph.invoke({
            "query": query,
            "logs": [],
            "iteration": 0,
        })

    st.subheader("Agent Activity Log")
    for log in result.get("logs", []):
        icon = {"researcher": "🔎", "analyst": "📊", "writer": "✍️"}.get(log["agent"], "🤖")
        with st.expander(f"{icon} **{log['agent'].title()}** — {log['action']}"):
            st.write(log["result"])

    st.divider()
    st.subheader("Research Report")
    st.markdown(result.get("report", "No report generated."))

    st.session_state.history.append({
        "query": query,
        "report": result.get("report", ""),
        "logs": result.get("logs", []),
    })

with st.sidebar:
    st.header("History")
    if not st.session_state.history:
        st.write("No research queries yet.")
    for i, item in enumerate(reversed(st.session_state.history)):
        with st.expander(f"Query {len(st.session_state.history) - i}"):
            st.write(item["query"])
