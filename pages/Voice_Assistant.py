import streamlit as st

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in


# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="Voice Health Assistant",
    page_icon="🎙️",
    layout="wide"
)


load_css()
init_session()


# --------------------------------
# LOGIN CHECK
# --------------------------------

if not is_logged_in():
    st.warning("Please login to use Voice Assistant.")
    st.switch_page("pages/Login.py")


# --------------------------------
# HEADER
# --------------------------------

st.title("🎙️ MediMind Voice Assistant")

st.subheader(
    "Hands-free AI healthcare companion"
)

st.write(
"""
Speak naturally and get instant health information.

You can ask:
- Symptoms information
- Medicine details
- Diet advice
- Exercise guidance
- Health tips
"""
)


st.divider()


# --------------------------------
# ASSISTANT STATUS
# --------------------------------

col1,col2,col3 = st.columns(3)


with col1:
    st.metric(
        "Assistant Status",
        "Online 🟢"
    )


with col2:
    st.metric(
        "Language Support",
        "English"
    )


with col3:
    st.metric(
        "AI Mode",
        "Healthcare"
    )


st.divider()



# --------------------------------
# VOICE INPUT SECTION
# --------------------------------

st.markdown(
"## 🎤 Speak Your Health Question"
)


voice_text = st.text_input(
    "Enter your voice converted text:",
    placeholder="Example: What are symptoms of fever?"
)



if st.button(
    "🤖 Analyze Voice Query"
):

    if voice_text:

        with st.spinner(
            "AI is analyzing..."
        ):

            # Connect your medical_bot.py here

            response = f"""
            Based on your question:

            "{voice_text}"

            MediMind AI recommends consulting
            healthcare professionals for proper
            diagnosis.

            Maintain healthy diet, hydration,
            and regular exercise.
            """

            st.success(
                "AI Response Generated"
            )


            st.info(response)


    else:

        st.warning(
            "Please enter your voice query first."
        )



# --------------------------------
# VOICE COMMANDS
# --------------------------------

st.divider()


st.markdown(
"## ⚡ Voice Commands"
)


commands = [
    "🩺 Tell me symptoms of diabetes",
    "🥗 Suggest a healthy diet",
    "💊 Explain medicine information",
    "🏃 Give me exercise tips",
    "❤️ How to improve heart health"
]


for cmd in commands:
    st.button(cmd)



# --------------------------------
# FUTURE AI FEATURES
# --------------------------------

st.divider()


st.markdown(
"""
## 🚀 Advanced Features

✅ Speech-to-Text Recognition  
✅ Natural Language Understanding  
✅ Text-to-Speech Response  
✅ Multi-language Support  
✅ Personal Health Memory  
✅ Emergency Voice Detection  

"""
)



# --------------------------------
# SAFETY NOTICE
# --------------------------------

st.warning(
"""
⚠️ MediMind Voice Assistant provides
health education only. It does not replace
a doctor or emergency medical service.
"""
)



footer()