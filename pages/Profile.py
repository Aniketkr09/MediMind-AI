import streamlit as st

from utils.ui import (
    load_css,
    hero,
    card,
    metric_card,
    health_status,
    footer
)

from utils.session import require_login

from utils.health_db import (
    save_profile,
    get_user_bmi
)



# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(

    page_title="MediMind AI Profile",

    page_icon="👤",

    layout="wide"

)



load_css()



# =====================================
# AUTH CHECK
# =====================================

require_login()



user_id = st.session_state.get(
    "user_id"
)


user_name = st.session_state.get(
    "user_name",
    "User"
)



# =====================================
# HEADER
# =====================================

hero(

    "👤 Personal Health Profile",

    f"""
    Welcome {user_name} 👋

    Manage your health information and get
    AI-powered wellness insights.
    """

)



# =====================================
# PROFILE INPUT
# =====================================


st.subheader(
    "📝 Health Information"
)



col1,col2 = st.columns(2)



with col1:


    age = st.number_input(

        "🎂 Age",

        min_value=1,

        max_value=120,

        value=21

    )



    height = st.number_input(

        "📏 Height (cm)",

        min_value=50.0,

        max_value=250.0,

        value=170.0

    )



with col2:


    weight = st.number_input(

        "⚖ Weight (kg)",

        min_value=10.0,

        max_value=300.0,

        value=65.0

    )


    activity = st.selectbox(

        "🏃 Activity Level",

        [

            "Low",

            "Moderate",

            "High"

        ]

    )



# =====================================
# BMI CALCULATION
# =====================================


height_m = height / 100


bmi = round(

    weight / (height_m ** 2),

    2

)



# Health Logic


if bmi < 18.5:


    status = "Underweight 🟡"

    message = (

        "Increase nutritious food and protein intake."

    )


    health_type="warning"



elif bmi < 25:


    status="Healthy 🟢"

    message=(

        "Maintain your current lifestyle."

    )


    health_type="good"



elif bmi < 30:


    status="Overweight 🟠"

    message=(

        "Increase physical activity and maintain diet."

    )


    health_type="warning"



else:


    status="High BMI 🔴"

    message=(

        "Focus on healthy habits and professional guidance."

    )


    health_type="danger"





# =====================================
# HEALTH DASHBOARD
# =====================================


st.divider()


st.subheader(

    "❤️ AI Health Overview"

)



c1,c2,c3 = st.columns(3)



with c1:


    metric_card(

        "BMI",

        bmi,

        "⚖"

    )



with c2:


    metric_card(

        "Activity",

        activity,

        "🏃"

    )



with c3:


    score = 90 if health_type=="good" else 75


    metric_card(

        "Health Score",

        f"{score}%",

        "❤️"

    )



# =====================================
# AI INSIGHT
# =====================================


health_status(

    "AI Wellness Analysis",

    status,

    message,

    health_type

)



# =====================================
# SAVE PROFILE
# =====================================


st.divider()



if st.button(

    "💾 Save Health Profile",

    use_container_width=True

):


    save_profile(

        user_id,

        age,

        height,

        weight,

        bmi

    )


    st.success(

        "Health profile saved successfully 🎉"

    )



# =====================================
# OLD RECORD
# =====================================


st.divider()


st.subheader(

    "📌 Previous Health Record"

)



old_bmi = get_user_bmi(

    user_id

)



if old_bmi:


    st.info(

        f"Latest BMI: {old_bmi}"

    )


else:


    st.write(

        "No previous health record found."

    )



# =====================================
# FEATURES
# =====================================


st.divider()


col1,col2,col3 = st.columns(3)



with col1:

    card(

        "🩺 AI Health",

        "Smart health analysis using AI."

    )



with col2:

    card(

        "📊 Analytics",

        "Track your health journey."

    )



with col3:

    card(

        "🤖 AI Assistant",

        "Personal wellness guidance."

    )



footer()