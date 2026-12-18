import os
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from ilyass_coder.agent import CodingAgent
from ilyass_coder.memory import FeedbackMemory

load_dotenv()
st.set_page_config(page_title="ILYASS AI CODEX", page_icon="⌘", layout="wide")
st.title("ILYASS AI CODEX")
st.caption("AI coding assistant — starter v0.1")

workspace = Path(os.getenv("WORKSPACE_DIR", "workspace")).resolve()
workspace.mkdir(parents=True, exist_ok=True)
agent = CodingAgent(workspace)
memory = FeedbackMemory(Path("ilyass_feedback.db"))

with st.sidebar:
    st.subheader("Project files")
    st.write(f"Workspace: `{workspace.name}/`")
    files = agent.list_files()
    st.code("\\n".join(files[:100]) if files else "Workspace is empty")
    st.caption("Do not add secrets or private data.")

task = st.text_area("What should I do with this project?", height=130,
                    placeholder="Review the project structure and identify likely bugs.")
if st.button("Analyze project", type="primary", disabled=not task.strip()):
    with st.spinner("Analyzing project..."):
        try:
            st.session_state["last_result"] = agent.analyze(task)
        except Exception as exc:
            st.error(f"Request failed: {exc}")

if "last_result" in st.session_state:
    st.subheader("Agent response")
    st.markdown(st.session_state["last_result"])
    st.divider()
    st.subheader("Was this useful?")
    c1, c2 = st.columns(2)
    if c1.button("Helpful"):
        memory.save(task, st.session_state["last_result"], "helpful")
        st.success("Feedback saved.")
    if c2.button("Needs improvement"):
        memory.save(task, st.session_state["last_result"], "needs_improvement")
        st.success("Feedback saved.")
