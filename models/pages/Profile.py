import json
from datetime import date

import streamlit as st

from utils.health_db import export_user_data, get_health_history, get_latest_profile, get_user_counts, save_health_data, save_profile
from utils.session import is_logged_in
from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="Your health profile · MediMind", page_icon="👤", layout="wide")
load_css()
render_app_sidebar()

if not is_logged_in():
    st.warning("Sign in to open your private health profile.")
    st.page_link("pages/Login.py", label="Sign in →")
    st.stop()

user_id = st.session_state["user_id"]
user_name = st.session_state.get("user_name") or "Your profile"
profile = get_latest_profile(user_id)
counts = get_user_counts(user_id)

st.markdown("<div class='mm-eyebrow'>YOUR ACCOUNT · YOUR CHOICES</div>", unsafe_allow_html=True)
st.title("Your health profile.")
st.caption("Keep a simple reference for yourself and prepare information to share with your care team when you choose.")

summary, privacy = st.columns([1.35, 1], gap="large")
with summary:
    with st.container(border=True):
        st.markdown(f"#### 👋 {user_name.split()[0]}'s snapshot")
        a, b, c = st.columns(3)
        a.metric("Adult BMI reference", f"{profile['bmi']:.1f}" if profile and profile["bmi"] else "—")
        b.metric("Saved profile entries", counts["snapshots"])
        c.metric("Daily check-ins", counts["checkins"])
        st.caption("BMI is a screening measure only. It does not diagnose a condition and cannot describe health on its own.")
with privacy:
    with st.container(border=True):
        st.markdown("#### 🔐 A private-by-design workspace")
        st.write("Your notes are stored in this app's local SQLite database and are linked to your account. Use the export below to keep a copy of the records you have saved.")
        st.caption("Anyone with access to this computer or its database may be able to view local records.")

st.markdown("### Profile details")
st.caption("Only enter details you are comfortable storing on this device. Saving creates a dated profile snapshot.")
with st.form("profile_details"):
    left, right = st.columns(2)
    with left:
        age = st.number_input("Age", min_value=18, max_value=120, value=min(120, max(18, int(profile["age"]))) if profile and profile["age"] else 18, step=1)
        height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=float(profile["height"]) if profile and profile["height"] else 170.0, step=0.5)
    with right:
        weight = st.number_input("Weight (kg)", min_value=10.0, max_value=350.0, value=float(profile["weight"]) if profile and profile["weight"] else 65.0, step=0.5)
        activity_options = ["Not recorded", "Low", "Moderate", "High"]
        current_activity = profile["activity"] if profile and profile["activity"] in activity_options else "Not recorded"
        activity = st.selectbox("Activity, in your own words", activity_options, index=activity_options.index(current_activity))
    bmi = round(float(weight) / ((float(height) / 100) ** 2), 1)
    st.info(f"Your current BMI reference is **{bmi:.1f}**. This number is not a diagnosis or a complete picture of health.")
    submitted = st.form_submit_button("Save a dated snapshot", type="primary", width="stretch")

if submitted:
    save_profile(user_id, int(age), float(height), float(weight), bmi, "" if activity == "Not recorded" else activity)
    save_health_data(user_id, bmi, None, "Personal BMI reference")
    st.success("Your profile snapshot is saved to this local account.")
    st.rerun()

st.markdown("### Your saved records")
with st.container(border=True):
    st.markdown("#### Take your information with you")
    st.write("Download a JSON copy of the profile entries, wellness check-ins, symptom notes and profile history saved to your account.")
    export_payload = {
        "product": "MediMind",
        "exported_on": date.today().isoformat(),
        "account_name": user_name,
        "records": export_user_data(user_id),
    }
    st.download_button(
        "Download my personal data (.json)",
        data=json.dumps(export_payload, ensure_ascii=False, indent=2, default=str),
        file_name=f"medimind-personal-data-{date.today().isoformat()}.json",
        mime="application/json",
        type="primary",
        width="stretch",
    )

history = get_health_history(user_id, limit=100)
if history:
    st.markdown("#### Profile history")
    st.dataframe([{"Date": row["date"], "BMI reference": row["bmi"], "Note": row["disease"]} for row in history], hide_index=True, width="stretch")
else:
    st.caption("Your saved profile snapshots will appear here.")

with st.expander("Privacy and care"):
    st.write("MediMind stores records locally and does not send this profile to an external AI service. Keep your computer and database private. BMI and activity are personal reference notes, not diagnoses, prescriptions or individualized care recommendations. Talk with a qualified clinician about your health.")

footer()
