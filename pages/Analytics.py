import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Analytics | MediMind AI",
    page_icon="📊",
    layout="wide"
)


load_css()
init_session()


# ==========================================
# LOGIN CHECK
# ==========================================

if not is_logged_in():

    st.warning(
        "Please login to access Analytics."
    )

    st.switch_page(
        "pages/Login.py"
    )


# ==========================================
# HEADER
# ==========================================

st.title(
    "📊 MediMind AI Analytics"
)

st.subheader(
    "Health insights and wellness performance tracking"
)


st.write(
"""
Analyze your health activities, wellness score,
AI interactions and lifestyle improvements.
"""
)


st.divider()



# ==========================================
# HEALTH METRICS
# ==========================================

st.markdown(
"## ❤️ Health Overview"
)


col1,col2,col3,col4 = st.columns(4)


with col1:

    st.metric(
        "Health Score",
        "86%",
        "+4%"
    )


with col2:

    st.metric(
        "AI Predictions",
        "12",
        "+3"
    )


with col3:

    st.metric(
        "Reports Generated",
        "8",
        "+2"
    )


with col4:

    st.metric(
        "Chat Sessions",
        "25",
        "+5"
    )



st.divider()



# ==========================================
# ANALYTICS DATA
# ==========================================

st.markdown(
"## 📈 Wellness Progress"
)



health_data = [

    [
        "Monday",
        75,
        7,
        2.0
    ],

    [
        "Tuesday",
        80,
        8,
        2.5
    ],

    [
        "Wednesday",
        82,
        7,
        2.7
    ],

    [
        "Thursday",
        86,
        8,
        3.0
    ],

    [
        "Friday",
        90,
        8,
        3.2
    ],

    [
        "Saturday",
        88,
        7,
        2.8
    ],

    [
        "Sunday",
        92,
        9,
        3.5
    ]

]


data = pd.DataFrame(

    health_data,

    columns=[
        "Day",
        "Health Score",
        "Sleep Hours",
        "Water Intake"
    ]

)



# ==========================================
# CHARTS
# ==========================================


col1,col2 = st.columns(2)



with col1:

    fig = px.line(

        data,

        x="Day",

        y="Health Score",

        markers=True,

        title="Health Score Trend"

    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



with col2:

    fig = px.bar(

        data,

        x="Day",

        y="Sleep Hours",

        title="Sleep Analysis"

    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



st.divider()



# ==========================================
# LIFESTYLE ANALYSIS
# ==========================================


st.markdown(
"## 🥗 Lifestyle Analysis"
)



col1,col2,col3 = st.columns(3)



with col1:

    st.info(
"""
💧 Hydration

Excellent

Average water intake:
3L/day
"""
    )


with col2:

    st.success(
"""
😴 Sleep

Healthy

Average:
8 hours/day
"""
    )


with col3:

    st.warning(
"""
🏃 Activity

Needs Improvement

Increase daily exercise
"""
    )



st.divider()



# ==========================================
# AI INSIGHTS
# ==========================================


st.markdown(
"## 🤖 AI Generated Insights"
)



insights = [

"✅ Your wellness score is improving",

"💧 Maintain daily hydration",

"🏃 Increase physical activity",

"😴 Keep consistent sleep schedule",

"🥗 Continue balanced nutrition"

]


for insight in insights:

    st.success(
        insight
    )



st.divider()



# ==========================================
# ACTIVITY HISTORY
# ==========================================


st.markdown(
"## 📋 Recent AI Activity"
)



activity_data = [

    [
        datetime.now().strftime("%d-%m-%Y"),
        "Disease Prediction",
        "Completed"
    ],

    [
        "20-07-2026",
        "Health Report",
        "Generated"
    ],

    [
        "19-07-2026",
        "Diet Recommendation",
        "Updated"
    ]

]


activity = pd.DataFrame(

    activity_data,

    columns=[
        "Date",
        "Activity",
        "Status"
    ]

)



st.dataframe(

    activity,

    use_container_width=True

)



st.divider()



# ==========================================
# DISCLAIMER
# ==========================================

st.warning(
"""
⚠️ Health analytics are AI-generated insights
for awareness purposes only and do not replace
professional medical advice.
"""
)



footer()