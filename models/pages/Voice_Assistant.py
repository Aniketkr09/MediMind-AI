import streamlit as st

from utils.health_assistant import get_response
from utils.session import is_logged_in
from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="Ask in your own words · MediMind", page_icon="🎙️", layout="wide")
load_css()
render_app_sidebar()
if not is_logged_in():
    st.warning("Sign in to use your private health-information workspace.")
    st.switch_page("pages/Login.py")

st.markdown("<div class='mm-eyebrow'>A QUICKER WAY TO ASK</div>", unsafe_allow_html=True)
st.title("Say it in your own words.")
st.write("Type a question, or use your device’s built-in keyboard dictation to speak it. MediMind shares general information from its local topic guide—it does not record or interpret audio.")

if "voice_reply" not in st.session_state:
    st.session_state.voice_reply = None

question = st.text_input("Your question", placeholder="For example: what should I write down before a doctor appointment?", key="voice_question")
if st.button("Find a starting point", type="primary", width="stretch"):
    st.session_state.voice_reply = get_response(question)

st.markdown("#### Try a topic")
cols = st.columns(3)
for col, text in zip(cols, ["What are gentle ways to improve sleep?", "How do I ask a pharmacist about a medicine?", "What details should I note about a symptom?"]):
    with col:
        if st.button(text, key=f"voice-topic-{text}", width="stretch"):
            st.session_state.voice_reply = get_response(text)

if st.session_state.voice_reply:
    with st.container(border=True):
        st.markdown("#### A general place to start")
        st.markdown(st.session_state.voice_reply)
        st.caption("This information cannot assess your personal situation. Ask a clinician or pharmacist for advice about your care.")

st.info("Want to listen? Use your browser or device’s built-in read-aloud accessibility controls.")
footer()
