from datetime import datetime
import streamlit as st

from utils.health_db import get_appointments, get_latest_profile, get_medications, get_symptom_notes, get_today_checkin
from utils.session import is_logged_in
from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="Your appointment brief · MediMind", page_icon="📋", layout="wide")
load_css()
render_app_sidebar()
if not is_logged_in():
    st.warning("Sign in to create a private appointment brief.")
    st.switch_page("pages/Login.py")

st.markdown("<div class='mm-eyebrow'>YOUR SAVED INFORMATION · READY TO TAKE WITH YOU</div>", unsafe_allow_html=True)
st.title("Your appointment brief.")
st.caption("A plain-language summary of the health details you chose to save—useful for a conversation with a clinician.")

user_id = st.session_state["user_id"]
profile = get_latest_profile(user_id)
checkin = get_today_checkin(user_id)
symptoms = get_symptom_notes(user_id, limit=1)
medications = [item for item in get_medications(user_id) if item["status"] == "Active"]
appointments = [item for item in get_appointments(user_id) if item["status"] == "Planned"]

left, right = st.columns(2, gap="large")
with left:
    with st.container(border=True):
        st.markdown("#### Saved health profile")
        if profile:
            st.metric("BMI reference", f"{profile['bmi']:.1f}" if profile["bmi"] else "Not recorded", help="A reference measurement only; not a diagnosis.")
            st.write(f"Age recorded: {profile['age'] if profile['age'] else 'Not recorded'}")
            st.write(f"Height recorded: {profile['height']} cm" if profile["height"] else "Height: not recorded")
            st.write(f"Weight recorded: {profile['weight']} kg" if profile["weight"] else "Weight: not recorded")
            st.write(f"Activity preference: {profile['activity']}" if profile["activity"] else "Activity preference: not recorded")
            st.caption(f"Last saved: {profile['created_at'] or 'Date not available'}")
        else:
            st.write("You have not saved a health profile yet.")
            st.page_link("pages/Profile.py", label="Add a health profile →")
with right:
    with st.container(border=True):
        st.markdown("#### Latest symptom note")
        if symptoms:
            item = symptoms[0]
            st.write(item["symptoms"])
            st.caption(f"{item['severity']} · noted over {item['duration_days']} day(s) · saved {item['recorded_at']}")
            if item["notes"]:
                st.write(item["notes"])
        else:
            st.write("You have not saved a symptom note yet.")
            st.page_link("pages/Symptom_Analyzer.py", label="Create a symptom note →")

with st.container(border=True):
    st.markdown("#### Today's wellness check-in")
    if checkin:
        st.write(f"Sleep: {checkin['sleep_hours']} hours · Water: {checkin['water_glasses']} glasses · Steps: {checkin['steps']:,} · How I felt: {checkin['mood']}")
    else:
        st.write("No check-in saved today.")

left, right = st.columns(2, gap="large")
with left:
    with st.container(border=True):
        st.markdown("#### Active medicines you recorded")
        if medications:
            for medicine in medications:
                st.write(f"**{medicine['name']}** · {medicine['instructions'] or 'Directions not recorded'}")
        else:
            st.caption("No active medicines recorded in your care planner.")
with right:
    with st.container(border=True):
        st.markdown("#### Upcoming visits")
        if appointments:
            for appointment in appointments[:5]:
                st.write(f"**{appointment['appointment_at']}** · {appointment['purpose']}")
                if appointment["questions"]:
                    st.caption(f"Questions: {appointment['questions']}")
        else:
            st.caption("No planned appointments recorded.")

lines = [
    "MEDIMIND · PERSONAL APPOINTMENT BRIEF",
    f"Prepared: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
    f"Prepared for: {st.session_state.get('user_name', 'Account holder')}",
    "",
    "LATEST SAVED HEALTH PROFILE",
    f"Age: {profile['age'] if profile and profile['age'] else 'Not recorded'}",
    f"Height: {profile['height']} cm" if profile and profile['height'] else "Height: not recorded",
    f"Weight: {profile['weight']} kg" if profile and profile['weight'] else "Weight: not recorded",
    f"Activity preference: {profile['activity']}" if profile and profile['activity'] else "Activity preference: not recorded",
    f"BMI reference: {profile['bmi']:.1f}" if profile and profile['bmi'] else "BMI reference: not recorded",
    "",
    "LATEST SAVED SYMPTOM NOTE",
]
if symptoms:
    item = symptoms[0]
    lines.extend([f"Symptoms: {item['symptoms']}", f"Personal description: {item['severity']}", f"Duration: {item['duration_days']} day(s)", f"Note: {item['notes'] or 'None'}"])
else:
    lines.append("No symptom note saved.")
lines.extend(["", "TODAY'S WELLNESS CHECK-IN"])
if checkin:
    lines.append(f"Sleep: {checkin['sleep_hours']} hours; water: {checkin['water_glasses']} glasses; steps: {checkin['steps']}; how I felt: {checkin['mood']}")
else:
    lines.append("No check-in saved today.")
lines.extend(["", "These notes are a personal summary, not a diagnosis or medical assessment. Please discuss your questions and health with a qualified professional."])
lines.extend(["", "ACTIVE MEDICINES I RECORDED"])
lines.extend([f"- {item['name']}: {item['instructions'] or 'Directions not recorded'}" for item in medications] or ["No active medicines recorded."])
lines.extend(["", "UPCOMING APPOINTMENTS"])
lines.extend([f"- {item['appointment_at']}: {item['purpose']}" + (f" (Questions: {item['questions']})" if item['questions'] else "") for item in appointments] or ["No planned appointments recorded."])

st.download_button("Download appointment brief", "\n".join(lines), file_name="medimind-appointment-brief.txt", mime="text/plain", type="primary", width="stretch")
st.info("This brief contains sensitive personal information. Download it only to a device you trust and share it only with people you choose.")
footer()
