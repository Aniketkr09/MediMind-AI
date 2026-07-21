import streamlit as st

from utils.ui import (
    load_css,
    hero,
    card,
    metric_card,
    feature_card,
    health_status,
    footer
)

from utils.session import (
    init_session,
    is_logged_in,
    logout_session
)


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="MediMind AI",
    page_icon="🧠",
    layout="wide"
)


# ==========================================
# INITIALIZE
# ==========================================

load_css()

init_session()



# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🧠 MediMind AI")

    st.caption(
        "AI Healthcare Platform"
    )

    st.divider()


    if is_logged_in():

        username = st.session_state.get(
            "user_name",
            "User"
        )

        st.success(
            f"Welcome {username} 👋"
        )


        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            logout_session()

            st.rerun()


    else:

        st.warning(
            "🔐 Please Login/Register"
        )



# ==========================================
# HOME
# ==========================================

hero(
    "🧠 MediMind AI",
    """
Your intelligent healthcare companion powered by
Artificial Intelligence and Machine Learning.

Monitor health.
Analyze symptoms.
Track wellness.
"""
)



# ==========================================
# USER DASHBOARD
# ==========================================

if is_logged_in():


    st.subheader(
        "📊 AI Health Dashboard"
    )


    col1,col2,col3,col4 = st.columns(4)


    with col1:

        metric_card(
            "Health Score",
            "92%",
            "❤️"
        )


    with col2:

        metric_card(
            "BMI Status",
            "Healthy",
            "⚖️"
        )


    with col3:

        metric_card(
            "AI Reports",
            "12",
            "🤖"
        )


    with col4:

        metric_card(
            "Wellness",
            "Active",
            "✨"
        )



    st.divider()


    st.subheader(
        "🚀 MediMind AI Services"
    )


    a,b,c = st.columns(3)


    with a:

        feature_card(
            "🩺 AI Health Analysis",
            "AI powered symptom understanding.",
            "🩺"
        )


    with b:

        feature_card(
            "📊 Analytics",
            "Track your health journey.",
            "📊"
        )


    with c:

        feature_card(
            "🤖 AI Assistant",
            "Personal wellness guidance.",
            "🤖"
        )



    health_status(
        "AI Health Report",
        "Excellent 🟢",
        "Maintain your healthy lifestyle.",
        "good"
    )



# ==========================================
# PUBLIC PAGE
# ==========================================

else:


    st.subheader(
        "✨ Why Choose MediMind AI?"
    )


    a,b,c = st.columns(3)


    with a:

        card(
            "🩺 AI Symptom Analysis",
            "Machine learning based health understanding.",
            "🩺"
        )


    with b:

        card(
            "📈 Smart Analytics",
            "Visualize health improvement journey.",
            "📈"
        )


    with c:

        card(
            "🤖 AI Assistant",
            "Personalized wellness guidance.",
            "🤖"
        )


    st.divider()


    st.info(
        """
🔐 Login or Register to unlock:

✓ Personal Health Profile

✓ AI Symptom Analysis

✓ Health Analytics

✓ Wellness Recommendations
"""
    )



footer()