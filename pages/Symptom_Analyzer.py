import streamlit as st
from datetime import datetime
import pandas as pd

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in


# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Symptom Analyzer | MediMind AI",
    page_icon="🩺",
    layout="wide"
)


load_css()
init_session()



# =====================================
# LOGIN CHECK
# =====================================

if not is_logged_in():

    st.warning(
        "Please login to access Symptom Analyzer."
    )

    st.switch_page(
        "pages/Login.py"
    )



# =====================================
# HEADER
# =====================================

st.title(
    "🩺 AI Symptom Analyzer"
)


st.subheader(
    "Understand your symptoms with Artificial Intelligence"
)


st.write(
"""
MediMind AI analyzes your symptoms,
severity and duration to provide health
awareness insights and recommended next steps.

⚠️ This tool does not replace professional medical advice.
"""
)



st.divider()



# =====================================
# PATIENT DETAILS
# =====================================

st.markdown(
"## 👤 Patient Details"
)


col1,col2,col3 = st.columns(3)


with col1:

    age = st.number_input(
        "Age",
        1,
        100,
        25
    )


with col2:

    gender = st.selectbox(
        "Gender",
        [
            "Male",
            "Female",
            "Other"
        ]
    )


with col3:

    duration = st.slider(
        "Symptoms Duration",
        1,
        365,
        3
    )



st.divider()



# =====================================
# SYMPTOM INPUT
# =====================================

st.markdown(
"## 🔍 Select Your Symptoms"
)



symptoms = [

"Fever",
"Cough",
"Headache",
"Fatigue",
"Body Pain",
"Sore Throat",
"Breathing Difficulty",
"Chest Pain",
"Stomach Pain",
"Nausea",
"Vomiting",
"Skin Rash",
"Itching",
"Joint Pain",
"Dizziness",
"High Thirst",
"Frequent Urination"

]


selected_symptoms = st.multiselect(
    "Choose symptoms",
    symptoms
)



severity = st.radio(
    "Symptom Severity",
    [
        "Mild",
        "Moderate",
        "Severe"
    ]
)



st.divider()



# =====================================
# ANALYSIS ENGINE
# =====================================

def analyze_symptoms(
        symptoms,
        severity,
        duration
):


    risk = "Low"


    if severity=="Severe":

        risk="High"


    elif severity=="Moderate":

        risk="Medium"



    causes=[]


    if "Fever" in symptoms:

        causes.append(
            "Viral infection or fever-related condition"
        )


    if "Cough" in symptoms:

        causes.append(
            "Respiratory infection possibility"
        )


    if "Chest Pain" in symptoms:

        causes.append(
            "Heart or respiratory related concern"
        )


    if "High Thirst" in symptoms:

        causes.append(
            "Blood sugar related condition possible"
        )


    if not causes:

        causes.append(
            "General health condition"
        )


    return risk, causes



# =====================================
# ANALYZE BUTTON
# =====================================

if st.button(
    "🧠 Analyze Symptoms"
):


    if not selected_symptoms:

        st.error(
            "Please select symptoms."
        )


    else:


        with st.spinner(
            "AI analyzing symptoms..."
        ):


            risk, causes = analyze_symptoms(
                selected_symptoms,
                severity,
                duration
            )



        st.success(
            "Analysis Complete"
        )



        st.markdown(
        "## 📊 Symptom Analysis Result"
        )


        c1,c2,c3 = st.columns(3)



        with c1:

            st.metric(
                "Risk Level",
                risk
            )


        with c2:

            st.metric(
                "Symptoms",
                len(selected_symptoms)
            )


        with c3:

            st.metric(
                "Duration",
                f"{duration} Days"
            )



        st.divider()



        # Possible causes

        st.markdown(
        "## 🔎 Possible Causes"
        )


        for cause in causes:

            st.info(
                cause
            )



        # Recommendations

        st.markdown(
        "## 💡 AI Recommendations"
        )



        recommendations = [

        "💧 Drink enough water",

        "😴 Take proper rest",

        "🥗 Maintain healthy diet",

        "🧘 Reduce stress",

        "📞 Consult doctor if symptoms worsen"

        ]



        for item in recommendations:

            st.success(
                item
            )



        # Specialist suggestion

        st.markdown(
        "## 👨‍⚕️ Suggested Specialist"
        )



        if "Skin Rash" in selected_symptoms:

            doctor="Dermatologist"


        elif "Chest Pain" in selected_symptoms:

            doctor="Cardiologist"


        elif "Joint Pain" in selected_symptoms:

            doctor="Orthopedic Specialist"


        else:

            doctor="General Physician"



        st.info(
            doctor
        )



        # History

        if "symptom_history" not in st.session_state:

            st.session_state.symptom_history=[]



        st.session_state.symptom_history.append(

            {

            "Date":
            datetime.now().strftime("%d-%m-%Y"),

            "Symptoms":
            ", ".join(selected_symptoms),

            "Risk":
            risk

            }

        )



# =====================================
# HISTORY
# =====================================

if "symptom_history" in st.session_state:


    st.divider()


    st.markdown(
    "## 📜 Analysis History"
    )


    st.dataframe(

        pd.DataFrame(
            st.session_state.symptom_history
        ),

        use_container_width=True

    )



# =====================================
# SAFETY
# =====================================

st.warning(
"""
⚠️ Medical Disclaimer:
This AI Symptom Analyzer provides health
awareness information only. Always consult
a qualified healthcare professional for
diagnosis and treatment.
"""
)



footer()