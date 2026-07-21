import streamlit as st
from datetime import datetime

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in


# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="Health Report | MediMind AI",
    page_icon="📄",
    layout="wide"
)


load_css()
init_session()


# --------------------------------
# LOGIN CHECK
# --------------------------------

if not is_logged_in():
    st.warning("Please login to access your health report.")
    st.switch_page("pages/Login.py")



# --------------------------------
# HEADER
# --------------------------------

st.title("📄 AI Health Report")

st.subheader(
    "Your personalized health summary powered by AI"
)


st.write(
"""
MediMind AI analyzes your health information
and generates meaningful insights to help you
maintain a healthier lifestyle.
"""
)


st.divider()



# --------------------------------
# USER HEALTH PROFILE
# --------------------------------

st.markdown("## 👤 Personal Health Information")


col1,col2,col3 = st.columns(3)


with col1:
    name = st.text_input(
        "Name",
        "User"
    )


with col2:
    age = st.number_input(
        "Age",
        10,
        100,
        22
    )


with col3:
    gender = st.selectbox(
        "Gender",
        [
            "Male",
            "Female",
            "Other"
        ]
    )



st.divider()



# --------------------------------
# HEALTH PARAMETERS
# --------------------------------

st.markdown(
"## 🩺 Health Parameters"
)


c1,c2,c3,c4 = st.columns(4)


with c1:
    weight = st.number_input(
        "Weight (kg)",
        20,
        200,
        65
    )


with c2:
    height = st.number_input(
        "Height (cm)",
        100,
        220,
        170
    )


with c3:
    sleep = st.slider(
        "Sleep Hours",
        0,
        12,
        7
    )


with c4:
    water = st.slider(
        "Water Glasses",
        0,
        15,
        8
    )



# BMI calculation

bmi = weight / ((height/100)**2)



st.divider()



# --------------------------------
# HEALTH SCORE
# --------------------------------

st.markdown(
"## 📊 AI Health Analysis"
)


col1,col2,col3 = st.columns(3)


with col1:
    st.metric(
        "BMI",
        round(bmi,2)
    )


with col2:

    wellness = min(
        int(
            (sleep/8*50)
            +
            (water/8*50)
        ),
        100
    )

    st.metric(
        "Wellness Score",
        f"{wellness}%"
    )


with col3:

    if bmi < 18.5:
        status="Underweight"

    elif bmi <25:
        status="Healthy"

    elif bmi <30:
        status="Overweight"

    else:
        status="High Risk"


    st.metric(
        "Health Status",
        status
    )



st.divider()



# --------------------------------
# AI INSIGHTS
# --------------------------------

st.markdown(
"## 🤖 AI Health Insights"
)



if status=="Healthy":

    st.success(
"""
✅ Your BMI is within a healthy range.

Recommendations:
- Continue balanced nutrition
- Maintain regular exercise
- Keep good sleep habits
"""
)


elif status=="Overweight":

    st.warning(
"""
⚠️ Your BMI indicates overweight.

Recommendations:
- Increase physical activity
- Reduce processed foods
- Maintain calorie balance
"""
)


else:

    st.info(
"""
ℹ️ Your health metrics need attention.

Recommendations:
- Follow a balanced diet
- Monitor your health regularly
- Consult a healthcare professional
"""
)



st.divider()



# --------------------------------
# REPORT GENERATION
# --------------------------------

st.markdown(
"## 📥 Generate Report"
)


if st.button(
    "Create Health Report"
):

    report = f"""
MediMind AI Health Report

Name: {name}
Age: {age}
Gender: {gender}

BMI: {round(bmi,2)}
Health Status: {status}
Wellness Score: {wellness}%

Generated:
{datetime.now()}
"""


    st.download_button(
        "📄 Download Report",
        report,
        file_name="MediMind_Health_Report.txt"
    )



# --------------------------------
# SAFETY NOTICE
# --------------------------------

st.warning(
"""
⚠️ This AI health report is for educational
purposes only and does not replace medical
diagnosis by qualified healthcare professionals.
"""
)


footer()