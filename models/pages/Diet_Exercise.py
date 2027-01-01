import streamlit as st

from utils.ui import load_css, footer, render_app_sidebar
from utils.session import init_session, is_logged_in
from utils.health_db import get_latest_profile, get_today_checkin, save_wellness_checkin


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
render_app_sidebar()


# -----------------------------
# AUTH CHECK
# -----------------------------

if not is_logged_in():
    st.warning("Please login to access your personalized health plan.")
    st.switch_page("pages/Login.py")


# -----------------------------
# HEADER
# -----------------------------

st.title("🥗 Food & movement")
st.subheader("Gentle ideas to make your own")

st.write(
    """
    Browse gentle, general lifestyle prompts and record the daily habits you choose to track.
    """
)


st.divider()


# -----------------------------
# HEALTH PROFILE
# -----------------------------

st.markdown("## 🧬 Your Health Profile")

profile = get_latest_profile(st.session_state["user_id"])
if profile:
    st.caption(f"Your saved profile: age {profile['age'] or 'not recorded'} · height {profile['height'] or 'not recorded'} cm · weight {profile['weight'] or 'not recorded'} kg. Edit it on your profile page.")
    st.page_link("pages/Profile.py", label="Edit saved health profile →")
else:
    st.caption("No profile is saved yet. General suggestions below do not use a personal medical assessment.")
    st.page_link("pages/Profile.py", label="Add a health profile →")


# -----------------------------
# GOAL SELECTION
# -----------------------------

st.markdown("## 🎯 Fitness Goal")


goal = st.selectbox(
    "Choose your goal",
    [
        "Enjoy food and movement",
        "Build strength gently",
        "Everyday energy",
        "A flexible routine",
    ]
)


st.divider()


# -----------------------------
# DIET PLAN
# -----------------------------

st.markdown("## 🍎 Food for thought")


diet_plans = {

"Enjoy food and movement":
[
"🥣 Try adding a fruit, vegetable or grain to a meal you already enjoy.",
"🥗 Choose satisfying foods that fit your tastes, culture and budget.",
"🍲 Regular meals may feel more manageable than strict food rules.",
"💧 Hydration needs vary; follow individual medical advice if you have fluid restrictions."
],

"Build strength gently":
[
"🥚 Include protein sources you enjoy as part of varied meals.",
"🍗 Explore meals that suit your appetite and routine.",
"🥤 Rest and recovery are part of physical activity.",
"🥜 Ask a qualified professional to adapt suggestions to your health needs."
],

"Everyday energy":
[
"🥗 Add variety in ways that suit your routine.",
"🍎 Fruit, vegetables, grains and protein all offer different nutrients.",
"💧 Drink according to your own thirst and medical guidance.",
"⚡ There is no single meal plan that works for everyone."
],

"A flexible routine":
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

st.markdown("## 🏋️ Movement to explore")


exercise = {

"Enjoy food and movement":
[
"🚶 Begin at a pace that feels manageable for you.",
"🕺 Walking, dancing and chair-based movement all count.",
"🌱 Build up gradually and include rest when needed."
],

"Build strength gently":
[
"💪 Choose strength activities that suit your ability.",
"🏋️ If you are new to activity, consider guidance on safe technique.",
"🌿 Pause if you experience unusual pain, breathlessness or dizziness."
],

"Everyday energy":
[
"🏃 Running / Cycling",
"🧘 Yoga & Stretching",
"🏋️ Full body workout"
],

"A flexible routine":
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


today = get_today_checkin(st.session_state["user_id"])
with st.form("daily_habit_record"):
    c1,c2,c3 = st.columns(3)
    with c1:
        water = st.slider("Glasses of water", 0, 16, min(16, int(today["water_glasses"])) if today else 6)
    with c2:
        sleep = st.slider("Hours of sleep", 0.0, 14.0, min(14.0, float(today["sleep_hours"])) if today else 7.0, step=0.5)
    with c3:
        steps = st.slider("Daily steps", 0, 20000, min(20000, int(today["steps"])) if today else 5000, step=500)
    mood_options = ["Great", "Good", "Okay", "Low", "Not recorded"]
    mood_before = today["mood"] if today and today["mood"] in mood_options else "Not recorded"
    mood = st.selectbox("How you felt", mood_options, index=mood_options.index(mood_before))
    saved = st.form_submit_button("Save today's check-in", type="primary", width="stretch")

if saved:
    save_wellness_checkin(st.session_state["user_id"], water, sleep, steps, mood)
    st.success("Saved. Your actual check-in is now available on your home page and trends dashboard.")
    st.rerun()

st.caption("This is a personal habit record, not a health score or prescribed target. Edit your note again any time today.")


# -----------------------------
# FOOTER
# -----------------------------

footer()
