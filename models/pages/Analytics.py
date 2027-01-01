import pandas as pd
import streamlit as st

from utils.health_db import get_health_history, get_wellness_history
from utils.session import is_logged_in
from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="Your wellness trends · MediMind", page_icon="📈", layout="wide")
load_css()
render_app_sidebar()
if not is_logged_in():
    st.warning("Sign in to view your private wellness trends.")
    st.page_link("pages/Login.py", label="Sign in →")
    st.stop()

st.markdown("<div class='mm-eyebrow'>YOUR PERSONAL DATA · PRIVATE TO YOUR ACCOUNT</div>", unsafe_allow_html=True)
st.title("Wellness, over time.")
st.caption("A clear view of the check-ins and health notes you have actually saved.")

user_id = st.session_state["user_id"]
wellness = get_wellness_history(user_id, limit=90)
health = get_health_history(user_id, limit=90)

if wellness:
    data = pd.DataFrame([dict(row) for row in wellness])
    data["checkin_date"] = pd.to_datetime(data["checkin_date"], errors="coerce")
    data = data.dropna(subset=["checkin_date"]).sort_values("checkin_date")
    if not data.empty:
        average_sleep = data["sleep_hours"].mean()
        average_water = data["water_glasses"].mean()
        logged_days = len(data)
        a, b, c = st.columns(3)
        a.metric("Days recorded", logged_days)
        b.metric("Typical sleep", f"{average_sleep:.1f} hours")
        c.metric("Typical hydration", f"{average_water:.1f} glasses")
        st.markdown("### Your own daily check-ins")
        st.caption("These charts show the values you chose to record. They are not health targets or medical assessments.")
        col1, col2 = st.columns(2, gap="large")
        with col1:
            st.markdown("#### Sleep")
            st.line_chart(data, x="checkin_date", y="sleep_hours", x_label="Date", y_label="Hours", color="#176d58")
        with col2:
            st.markdown("#### Hydration")
            st.line_chart(data, x="checkin_date", y="water_glasses", x_label="Date", y_label="Glasses", color="#58828a")
        st.markdown("#### Steps")
        st.bar_chart(data, x="checkin_date", y="steps", x_label="Date", y_label="Steps", color="#bb8660")
        st.markdown("### Your recent check-ins")
        display = data.sort_values("checkin_date", ascending=False).copy()
        display["checkin_date"] = display["checkin_date"].dt.strftime("%b %d, %Y")
        display = display.rename(columns={"checkin_date": "Date", "water_glasses": "Glasses of water", "sleep_hours": "Sleep (hours)", "steps": "Steps", "mood": "How you felt"})
        st.dataframe(display[["Date", "Glasses of water", "Sleep (hours)", "Steps", "How you felt"]], width="stretch", hide_index=True)
else:
    with st.container(border=True):
        st.markdown("### Your story starts with one small note.")
        st.write("Record a check-in on your home page and come back to see your own sleep, hydration and movement patterns here. This view will fill in over time; nothing is estimated or filled in for you.")
        st.page_link("App.py", label="Add today's check-in →", width="stretch")

if health:
    st.markdown("### Health profile history")
    history = pd.DataFrame([dict(row) for row in health])
    history = history.rename(columns={"date": "Date", "bmi": "BMI reference", "health_score": "Recorded wellness score", "disease": "Note"})
    if "Date" in history:
        history["Date"] = pd.to_datetime(history["Date"], errors="coerce").dt.strftime("%b %d, %Y")
    st.dataframe(history[[c for c in ["Date", "BMI reference", "Note"] if c in history]], width="stretch", hide_index=True)

st.caption("Wellness patterns are personal reflections—not diagnoses, predicted risk or a substitute for professional care.")
footer()
