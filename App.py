
"""MediMind AI — Personal Health and Wellness Workspace."""

from datetime import date
import streamlit as st

from utils.ui import (
    load_css,
    hero,
    footer,
    render_app_sidebar,
)

from utils.health_db import (
    get_latest_profile,
    get_today_checkin,
    get_user_counts,
    save_wellness_checkin,
)

from utils.session import (
    init_session,
    is_logged_in,
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MediMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# INITIALIZATION
# --------------------------------------------------

init_session()
load_css()
render_app_sidebar()


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

hero(
    "A little more clarity.\nA little more care.",
    "Your considered space to notice patterns, build gentler routines and find more approachable health information."
)


# --------------------------------------------------
# LOGGED-IN DASHBOARD
# --------------------------------------------------

if is_logged_in():

    user_id = st.session_state.get("user_id")

    profile = get_latest_profile(user_id)
    checkin = get_today_checkin(user_id)
    counts = get_user_counts(user_id)

    st.markdown(
        f"<div class='mm-kicker'>TODAY · "
        f"{date.today().strftime('%A, %B %d').replace(' 0', ' ')}</div>",
        unsafe_allow_html=True
    )

    username = st.session_state.get("user_name", "friend")

    st.subheader(
        f"Welcome back, {username.split()[0]}."
    )

    st.caption(
        "Small, repeatable steps matter more than perfect days."
    )

    # HEALTH METRICS

    metrics = st.columns(4)

    bmi = profile.get("bmi") if profile else None

    metrics[0].metric(
        "Your latest BMI",
        f"{bmi:.1f}" if bmi else "—",
        help="A reference measurement, not a diagnosis."
    )

    metrics[1].metric(
        "Daily check-in",
        "Logged" if checkin else "Not yet",
        help="A check-in is saved only when you choose to save it."
    )

    metrics[2].metric(
        "Days you have checked in",
        counts["checkins"]
    )

    metrics[3].metric(
        "Saved health history entries",
        counts["snapshots"]
    )


    # DAILY WELLNESS CHECK-IN

    left, right = st.columns([1.15, 0.85], gap="large")

    with left:

        with st.container(border=True):

            st.markdown("#### A quick check-in")

            st.caption(
                "Your private daily snapshot. Change or update it any time today."
            )

            with st.form("daily_wellness_checkin"):

                a, b = st.columns(2)

                water = a.slider(
                    "Glasses of water",
                    0,
                    16,
                    int(checkin["water_glasses"]) if checkin else 6
                )

                sleep = b.slider(
                    "Hours of sleep",
                    0.0,
                    14.0,
                    float(checkin["sleep_hours"]) if checkin else 7.0,
                    step=0.5
                )

                steps = a.number_input(
                    "Steps walked",
                    min_value=0,
                    max_value=100000,
                    value=int(checkin["steps"]) if checkin else 4000,
                    step=500
                )

                mood_options = [
                    "Great",
                    "Good",
                    "Okay",
                    "Low",
                    "Not recorded"
                ]

                saved_mood = (
                    checkin["mood"] if checkin else "Okay"
                )

                mood = b.selectbox(
                    "How are you feeling?",
                    mood_options,
                    index=(
                        mood_options.index(saved_mood)
                        if saved_mood in mood_options
                        else 2
                    )
                )

                save = st.form_submit_button(
                    "Save today's check-in",
                    type="primary",
                    width="stretch"
                )

            if save:

                save_wellness_checkin(
                    user_id,
                    water,
                    sleep,
                    steps,
                    mood
                )

                st.success(
                    "Your check-in has been saved to your private workspace."
                )

                st.rerun()


    # PERSONAL WELLNESS INFORMATION

    with right:

        with st.container(border=True):

            st.markdown("#### Your space, your pace")

            st.write(
                "Keep a private health profile, reflect on daily habits, "
                "explore evidence-conscious health information and take "
                "a helpful summary to your next appointment."
            )

            st.markdown(
                "<span class='mm-chip'>PRIVATE BY ACCOUNT</span> "
                "&nbsp; "
                "<span class='mm-chip'>NO DIAGNOSES</span>",
                unsafe_allow_html=True
            )

            st.write("")

            st.page_link(
                "pages/Profile.py",
                label="Add your health profile →",
                width="stretch"
            )

            st.page_link(
                "pages/Analytics.py",
                label="See your actual check-in trends →",
                width="stretch"
            )


    # HEALTHCARE TOOLS

    st.markdown("#### A thoughtful place to start")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        with st.container(border=True):

            st.markdown("### 🩺 Make sense of a symptom")

            st.caption(
                "Organise what you are feeling and prepare a useful note for a clinician."
            )

            st.page_link(
                "pages/Symptom_Analyzer.py",
                label="Open symptom journal →"
            )

    with c2:

        with st.container(border=True):

            st.markdown("### 💊 Look up a medicine")

            st.caption(
                "Browse the medicine library and find safety information to discuss with a pharmacist."
            )

            st.page_link(
                "pages/Medicine_Guide.py",
                label="Explore medicine library →"
            )

    with c3:

        with st.container(border=True):

            st.markdown("### ✳️ Ask a health question")

            st.caption(
                "Get plain-language health education and know when to involve a professional."
            )

            st.page_link(
                "pages/AI_Chatbot.py",
                label="Open health companion →"
            )

    with c4:

        with st.container(border=True):

            st.markdown("### 🗓️ Plan your care")

            st.caption(
                "Keep your medication list and appointment questions together for visits with your care team."
            )

            st.page_link(
                "pages/Care_Planner.py",
                label="Open care planner →"
            )

    with st.container(border=True):

        st.markdown("### 🌿 Take a one-minute reset")

        st.caption(
            "A quiet, browser-based pause with a gentle breathing pace. "
            "No account data is collected by the exercise."
        )

        st.page_link(
            "pages/Reset_Room.py",
            label="Open the reset room →"
        )


# --------------------------------------------------
# PUBLIC DASHBOARD
# --------------------------------------------------

else:

    st.markdown(
        "<div class='mm-kicker'>"
        "A MORE THOUGHTFUL WAY TO CARE FOR YOURSELF"
        "</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "### Health information, with a human touch."
    )

    st.write(
        "MediMind brings your daily wellness notes, approachable "
        "health information and useful appointment preparation "
        "together in one quiet, personal space."
    )

    st.markdown("\n")

    a, b, c = st.columns(3)

    features = [
        (
            "01 · NOTICE",
            "Notice your patterns",
            "Keep a simple daily record of hydration, sleep, movement and how you feel."
        ),
        (
            "02 · UNDERSTAND",
            "Find clear information",
            "Explore approachable medicine and health information with careful safety reminders."
        ),
        (
            "03 · TAKE IT WITH YOU",
            "Feel prepared for care",
            "Build a more useful summary of your own notes for a conversation with your care team."
        )
    ]

    for col, (icon, title, description) in zip(
        [a, b, c], features
    ):

        with col:

            with st.container(border=True):

                st.markdown(
                    f"<div class='mm-eyebrow'>{icon}</div>",
                    unsafe_allow_html=True
                )

                st.markdown(f"### {title}")

                st.caption(description)

    st.page_link(
        "pages/Reset_Room.py",
        label="Try the one-minute reset →",
        width="stretch"
    )

    st.markdown("\n")

    left, right = st.columns(2)

    with left:

        st.page_link(
            "pages/Register.py",
            label="Create your private wellness space →",
            width="stretch"
        )

    with right:

        st.page_link(
            "pages/Login.py",
            label="Already have an account? Sign in →",
            width="stretch"
        )


# --------------------------------------------------
# HEALTH AND SAFETY
# --------------------------------------------------

with st.expander("A note on care and safety"):

    st.info(
        "MediMind is a health literacy and wellness tracking tool. "
        "It cannot diagnose conditions, evaluate emergencies, or replace "
        "care from a qualified clinician or pharmacist. Predictions and "
        "generated responses are educational and can be wrong. "
        "For serious, sudden or worsening symptoms, contact local "
        "emergency services or a health professional."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

footer()
