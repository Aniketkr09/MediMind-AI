import streamlit as st

from utils.health_assistant import get_response
from utils.session import init_session, is_logged_in
from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="Health companion · MediMind", page_icon="✳️", layout="wide")
load_css()
init_session()
render_app_sidebar()
if not is_logged_in():
    st.warning("Sign in to open your private health-information workspace.")
    st.switch_page("pages/Login.py")

st.markdown("<div class='mm-eyebrow'>GENERAL HEALTH INFORMATION · AVAILABLE OFFLINE</div>", unsafe_allow_html=True)
st.title("A calmer place to ask.")
st.caption("Browse everyday health information and medicine-library entries. Replies use a small, local topic guide—not a clinician, diagnosis or personal care plan.")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.markdown("### Conversation")
    st.caption(f"{len(st.session_state.messages) // 2} questions in this session")
    if st.button("Clear conversation", width="stretch"):
        st.session_state.messages = []
        st.rerun()

with st.container(border=True):
    st.markdown("#### Good places to begin")
    st.caption("Choose a topic to get a clear, general starting point.")
    suggestions = ["What are some everyday sleep habits?", "How can I stay active safely?", "What can a medicine pharmacist help with?"]
    cols = st.columns(len(suggestions))
    for col, suggestion in zip(cols, suggestions):
        with col:
            if st.button(suggestion, key=f"suggest-{suggestion}", width="stretch"):
                st.session_state.messages.extend([
                    {"role": "user", "content": suggestion},
                    {"role": "assistant", "content": get_response(suggestion)},
                ])
                st.rerun()

st.markdown("### Your conversation")
if not st.session_state.messages:
    st.info("Ask about a common symptom, nutrition, movement, sleep or general medicine safety.")
else:
    for message in st.session_state.messages[-24:]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

question = st.chat_input("Ask a general health-information question…", max_chars=1000)
if question:
    st.session_state.messages.extend([
        {"role": "user", "content": question},
        {"role": "assistant", "content": get_response(question)},
    ])
    st.rerun()

st.warning("This information is educational, not an assessment. For severe, sudden or worsening symptoms, contact local emergency services or a healthcare professional.")
footer()
