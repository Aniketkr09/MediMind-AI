import streamlit as st
from datetime import datetime

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Dashboard | MediMind AI",
    page_icon="🧠",
    layout="wide"
)


load_css()
init_session()



# ==========================================
# LOGIN CHECK
# ==========================================

if not is_logged_in():

    st.warning(
        "Please login to access Dashboard."
    )

    st.switch_page(
        "pages/Login.py"
    )



# ==========================================
# HEADER
# ==========================================

st.title(
    "🧠 MediMind AI Dashboard"
)


st.subheader(
    "Your intelligent healthcare command center"
)


st.write(
"""
Monitor your health, access AI-powered tools,
and get personalized wellness insights from one place.
"""
)



st.divider()



# ==========================================
# WELCOME CARD
# ==========================================

st.markdown(
"""
## 👋 Welcome Back!

Your AI healthcare companion is ready to help you
understand symptoms, maintain fitness and track wellness.
"""
)



# ==========================================
# HEALTH OVERVIEW
# ==========================================

st.markdown(
"## ❤️ Health Overview"
)



col1,col2,col3,col4 = st.columns(4)



with col1:

    st.metric(
        "Health Score",
        "86%",
        "+5%"
    )


with col2:

    st.metric(
        "BMI",
        "22.4",
        "Healthy"
    )


with col3:

    st.metric(
        "Water Intake",
        "2.5 L",
        "+0.5 L"
    )


with col4:

    st.metric(
        "Sleep",
        "7.5 hrs",
        "Good"
    )



st.divider()



# ==========================================
# AI FEATURES
# ==========================================

st.markdown(
"## 🤖 AI Healthcare Tools"
)



col1,col2,col3 = st.columns(3)



with col1:

    st.markdown(
    """
    ### 🩺 Disease Prediction

    Analyze symptoms using
    Machine Learning models.
    """
    )

    if st.button(
        "Open Prediction"
    ):

        st.switch_page(
            "pages/Disease_Prediction.py"
        )



with col2:

    st.markdown(
    """
    ### 🤖 AI Chatbot

    Ask health questions
    with AI assistant.
    """
    )


    if st.button(
        "Open Chatbot"
    ):

        st.switch_page(
            "pages/AI_Chatbot.py"
        )



with col3:

    st.markdown(
    """
    ### 🥗 Diet & Exercise

    Get personalized lifestyle
    recommendations.
    """
    )


    if st.button(
        "Open Fitness"
    ):

        st.switch_page(
            "pages/Diet_Exercise.py"
        )



st.divider()



# ==========================================
# WELLNESS TRACKER
# ==========================================

st.markdown(
"## 📊 Daily Wellness Tracker"
)



c1,c2,c3 = st.columns(3)



with c1:

    exercise = st.progress(
        0.75
    )

    st.write(
        "🏃 Exercise Goal: 75%"
    )



with c2:

    water = st.progress(
        0.85
    )

    st.write(
        "💧 Water Goal: 85%"
    )



with c3:

    sleep = st.progress(
        0.90
    )

    st.write(
        "😴 Sleep Goal: 90%"
    )



st.divider()



# ==========================================
# AI INSIGHTS
# ==========================================

st.markdown(
"## 🧠 AI Health Insights"
)



insights = [

"✅ Your sleep pattern looks healthy",

"🥗 Maintain balanced nutrition",

"🚶 Try 30 minutes daily activity",

"💧 Continue proper hydration"

]


for item in insights:

    st.success(
        item
    )



st.divider()



# ==========================================
# RECENT ACTIVITY
# ==========================================

st.markdown(
"## 📌 Recent Activity"
)


activity = [

{
"Activity":"Disease Prediction",
"Status":"Completed",
"Date":"Today"
},


{
"Activity":"Health Report Generated",
"Status":"Available",
"Date":datetime.now().strftime("%d-%m-%Y")
},


{
"Activity":"Diet Plan Updated",
"Status":"Completed",
"Date":"Yesterday"
}

]


st.table(
    activity
)



st.divider()



# ==========================================
# EMERGENCY PANEL
# ==========================================

st.markdown(
"## 🚨 Emergency Support"
)


st.error(
"""
If you experience severe chest pain,
breathing difficulty, unconsciousness,
or emergency symptoms, contact medical
services immediately.
"""
)



# ==========================================
# FOOTER
# ==========================================

footer()