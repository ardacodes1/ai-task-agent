import streamlit as st
from src.agent import run_agent

st.set_page_config(
    page_title="AI Task Execution Agent",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 36px;
    font-weight: 800;
}
.subtitle {
    text-align: center;
    color: #666;
    margin-bottom: 30px;
}
.card {
    padding: 18px;
    border-radius: 14px;
    background-color: #f7f7f9;
    margin-bottom: 14px;
}
.success {
    color: #16803c;
    font-weight: 700;
}
.warning {
    color: #b7791f;
    font-weight: 700;
}
.error {
    color: #c53030;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>🤖 AI Task Execution Agent</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>A smart assistant that understands tasks, asks questions, uses tools, and summarizes results.</div>",
    unsafe_allow_html=True
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_request" not in st.session_state:
    st.session_state.pending_request = None


def format_status(status):
    if status == "success":
        return "✅ Success"
    if status == "partial_success":
        return "🟡 Partial Success"
    if status == "needs_clarification":
        return "❓ Needs Clarification"
    if status == "failed":
        return "❌ Failed"
    return status


def render_agent_response(response):
    status = response.get("status", "unknown")
    intent = response.get("intent", "unknown")

    st.markdown("### Final Summary")

    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**Status:** {format_status(status)}")
    with col2:
        st.info(f"**Intent:** {intent}")

    steps = response.get("steps", [])
    if steps:
        st.markdown("### 🧠 Reasoning Steps")
        for step in steps:
            st.markdown(f"- ✅ {step}")

    if response.get("clarifying_question"):
        st.warning(f"❓ {response['clarifying_question']}")

    result = response.get("result")
    if result:
        st.markdown("### 🛠 Tool Result")
        st.json(result)

    blockers = response.get("blockers", [])
    if blockers:
        st.markdown("### ⚠️ Blockers")
        for blocker in blockers:
            st.error(blocker)


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "assistant" and isinstance(msg["content"], dict):
            render_agent_response(msg["content"])
        else:
            st.markdown(msg["content"])

with st.sidebar:
    st.header("Project Info")
    st.write("This project demonstrates:")
    st.write("✅ Intent detection")
    st.write("✅ Task decomposition")
    st.write("✅ Clarifying questions")
    st.write("✅ Tool usage")
    st.write("✅ Failure handling")
    st.write("✅ Final summary")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.pending_request = None
        st.rerun()

user_input = st.chat_input("Type your request...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    if st.session_state.pending_request:
        combined_request = st.session_state.pending_request + " " + user_input
        st.session_state.pending_request = None
    else:
        combined_request = user_input

    response = run_agent(combined_request)

    if response.get("status") == "needs_clarification":
        st.session_state.pending_request = combined_request

    st.session_state.messages.append({"role": "assistant", "content": response})

    st.rerun()