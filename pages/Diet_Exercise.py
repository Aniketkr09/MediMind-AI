import streamlit as st

from utils.ui import load_css, card, metric_card, footer
from utils.session import init_session, is_logged_in


# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="Diet & Exercise | MediMind AI",
    page_icon="🥗",
    layout="wide"
)


load_css()
init_session()


# -----------------------------
# AUTH CHECK
# -----------------------------

if not is_logged_in():
    st.warning("Please login to access your personalized health plan.")
    st.switch_page("pages/Login.py")


# -----------------------------
# HEADER
# -----------------------------

st.title("🥗 Diet & Exercise Intelligence")
st.subheader(
    "AI-powered lifestyle guidance for a healthier you"
)

st.write(
    """
    Get personalized nutrition suggestions, workout routines,
    and daily wellness recommendations designed around your goals.
    """
)


st.divider()


# -----------------------------
# HEALTH PROFILE
# -----------------------------

st.markdown("## 🧬 Your Health Profile")


col1, col2, col3 = st.columns(3)


with col1:
    age = st.number_input(
        "Age",
        min_value=10,
        max_value=100,
        value=22
    )


with col2:
    weight = st.number_input(
        "Weight (kg)",
        min_value=20,
        max_value=200,
        value=65
    )


with col3:
    height = st.number_input(
        "Height (cm)",
        min_value=100,
        max_value=220,
        value=170
    )


if height:
    bmi = weight / ((height/100) ** 2)

    st.metric(
        "Your BMI",
        round(bmi,2)
    )


# -----------------------------
# GOAL SELECTION
# -----------------------------

st.markdown("## 🎯 Fitness Goal")


goal = st.selectbox(
    "Choose your goal",
    [
        "Weight Loss",
        "Muscle Gain",
        "Maintain Fitness",
        "Healthy Lifestyle"
    ]
)


st.divider()


# -----------------------------
# DIET PLAN
# -----------------------------

st.markdown("## 🍎 AI Diet Recommendation")


diet_plans = {

"Weight Loss":
[
"🥣 Breakfast: Oats + Fruits + Protein",
"🥗 Lunch: Brown rice + Vegetables + Dal",
"🍲 Dinner: Light protein-rich meal",
"💧 Drink 2.5-3L water daily"
],

"Muscle Gain":
[
"🥚 Breakfast: Eggs/Porridge + Nuts",
"🍗 Lunch: High protein meal",
"🥤 Post workout protein shake",
"🥜 Add healthy calories"
],

"Maintain Fitness":
[
"🥗 Balanced diet with vegetables",
"🍎 Fruits and whole grains",
"💧 Stay hydrated",
"⚡ Maintain calorie balance"
],

"Healthy Lifestyle":
[
"🥦 More vegetables",
"🚫 Reduce processed food",
"😴 Sleep 7-8 hours",
"🏃 Daily physical activity"
]

}


for item in diet_plans[goal]:
    st.success(item)



# -----------------------------
# EXERCISE PLAN
# -----------------------------

st.markdown("## 🏋️ Smart Exercise Routine")


exercise = {

"Weight Loss":
[
"🔥 30 min Cardio",
"🚶 8000+ steps daily",
"🏋️ Strength training 3 days/week"
],

"Muscle Gain":
[
"🏋️ Weight training 5 days/week",
"💪 Progressive overload",
"🥤 Recovery nutrition"
],

"Maintain Fitness":
[
"🏃 Running / Cycling",
"🧘 Yoga & Stretching",
"🏋️ Full body workout"
],

"Healthy Lifestyle":
[
"🚶 Daily walking",
"🧘 Meditation",
"🤸 Mobility exercises"
]

}


for item in exercise[goal]:
    st.info(item)



st.divider()


# -----------------------------
# DAILY TRACKER
# -----------------------------

st.markdown("## 📊 Daily Wellness Tracker")


c1,c2,c3 = st.columns(3)


with c1:
    water = st.slider(
        "Water Intake (Glasses)",
        0,
        15,
        6
    )


with c2:
    sleep = st.slider(
        "Sleep Hours",
        0,
        12,
        7
    )


with c3:
    steps = st.slider(
        "Daily Steps",
        0,
        20000,
        5000
    )


if st.button("Generate Wellness Score"):

    score = (
        (water/8)*30 +
        (sleep/8)*30 +
        (steps/10000)*40
    )

    score = min(int(score),100)


    st.success(
        f"Your Wellness Score: {score}/100"
    )


# -----------------------------
# FOOTER
# -----------------------------

footer()