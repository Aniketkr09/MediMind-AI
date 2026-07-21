import streamlit as st

from utils.ui import load_css, footer
from utils.session import init_session, is_logged_in
from utils.prediction import (
    predict_disease,
    calculate_risk,
    get_recommendations,
    SYMPTOMS
)


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(

    page_title="Disease Prediction | MediMind AI",

    page_icon="🧬",

    layout="wide"

)


load_css()
init_session()



# ==========================================
# LOGIN CHECK
# ==========================================

if not is_logged_in():

    st.warning(
        "Please login first"
    )

    st.switch_page(
        "pages/Login.py"
    )



# ==========================================
# HEADER
# ==========================================

st.title(
    "🧬 AI Disease Prediction"
)


st.write(
"""
MediMind AI uses Machine Learning to analyze
symptoms and predict possible health conditions.
"""
)


st.divider()



# ==========================================
# SYMPTOM SELECTION
# ==========================================

st.subheader(
    "Select Your Symptoms"
)



selected_symptoms = st.multiselect(

    "Choose symptoms",

    SYMPTOMS

)



# ==========================================
# PREDICTION BUTTON
# ==========================================


if st.button(
    "🔍 Analyze Symptoms"
):


    if len(selected_symptoms)==0:


        st.warning(
            "Please select at least one symptom"
        )



    else:


        result = predict_disease(
            selected_symptoms
        )



        st.divider()



        if result["status"] == "success":


            disease = result["disease"]


            confidence = result["confidence"]



            risk = calculate_risk(
                confidence
            )



            # ==========================
            # RESULT CARD
            # ==========================


            st.success(
                "Prediction Completed"
            )


            col1,col2,col3 = st.columns(3)



            with col1:

                st.metric(

                    "Predicted Disease",

                    disease

                )



            with col2:

                st.metric(

                    "Confidence",

                    f"{confidence}%"

                )



            with col3:

                st.metric(

                    "Risk Level",

                    risk

                )



            st.progress(

                int(confidence)

            )



            st.divider()



            # ==========================
            # AI RECOMMENDATION
            # ==========================


            st.subheader(
                "🤖 AI Health Recommendations"
            )


            recommendations = get_recommendations(
                disease
            )


            for item in recommendations:

                st.info(
                    "✅ " + item
                )



            st.divider()



            st.subheader(
                "Selected Symptoms"
            )


            for symptom in selected_symptoms:

                st.write(
                    "• " + symptom
                )



        else:


            st.error(

                result.get(

                    "disease",

                    "Prediction failed"

                )

            )



            if "error" in result:

                st.code(
                    result["error"]
                )




# ==========================================
# DISCLAIMER
# ==========================================


st.warning(
"""
⚠️ Disclaimer:
This AI prediction is only for educational
and awareness purposes. It is not a medical
diagnosis. Always consult a qualified doctor.
"""
)



footer()