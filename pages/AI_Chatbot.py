import streamlit as st
from datetime import datetime

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in
from chatbot.medical_bot import get_response


# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="AI Health Assistant",
    page_icon="🤖",
    layout="wide"
)


load_css()
init_session()


# -----------------------------
# AUTHENTICATION
# -----------------------------

if not is_logged_in():
    st.warning("Please login to access AI Health Assistant.")
    st.switch_page("pages/Login.py")


# -----------------------------
# HEADER
# -----------------------------

st.title("🤖 MediMind AI Health Assistant")

st.markdown(
"""
Your intelligent healthcare companion powered by
Artificial Intelligence.

Ask questions about:
- Symptoms
- Diseases
- Medicines
- Nutrition
- Fitness
- General health guidance

⚠️ This AI provides educational information and does not replace professional medical advice.
"""
)


st.divider()


# -----------------------------
# SESSION CHAT STORAGE
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# -----------------------------
# QUICK QUESTIONS
# -----------------------------

st.markdown("### 💡 Quick Health Questions")


col1,col2,col3,col4 = st.columns(4)


questions = [
    "Symptoms of diabetes?",
    "Healthy diet tips?",
    "How to improve immunity?",
    "Exercise for beginners?"
]


for col,question in zip(
    [col1,col2,col3,col4],
    questions
):

    with col:
        if st.button(question):
            st.session_state.messages.append(
                {
                    "role":"user",
                    "content":question
                }
            )


# -----------------------------
# DISPLAY CHAT
# -----------------------------


st.markdown("## 💬 Conversation")


for message in st.session_state.messages:

    if message["role"]=="user":

        with st.chat_message("user"):
            st.write(message["content"])


    else:

        with st.chat_message("assistant"):
            st.write(message["content"])



# -----------------------------
# CHAT INPUT
# -----------------------------


user_input = st.chat_input(
    "Ask your health question..."
)


if user_input:


    st.session_state.messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )


    with st.chat_message("user"):
        st.write(user_input)



    # AI RESPONSE

    with st.chat_message("assistant"):

        with st.spinner(
            "Analyzing your health query..."
        ):


            try:

                response = get_response(
                    user_input
                )


            except:

                response = """
                I can help you understand
                general health information.
                Please consult a doctor for
                diagnosis or treatment.
                """


            st.write(response)



    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response
        }
    )



# -----------------------------
# HEALTH SAFETY PANEL
# -----------------------------

st.divider()


st.markdown(
"""
### 🚨 Emergency Health Guidance

If someone has:

- Severe chest pain
- Difficulty breathing
- Loss of consciousness
- Serious injury

Please contact emergency medical services immediately.

"""
)



footer()