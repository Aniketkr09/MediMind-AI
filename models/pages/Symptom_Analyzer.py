from datetime import datetime
import pandas as pd
import streamlit as st

from utils.health_db import get_symptom_notes, save_symptom_note
from utils.session import is_logged_in
from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="Symptom journal · MediMind", page_icon="🩺", layout="wide")
load_css()
render_app_sidebar()
if not is_logged_in():
    st.warning("Sign in to create a private symptom note.")
    st.switch_page("pages/Login.py")

st.markdown("<div class='mm-eyebrow'>PERSONAL NOTES · FOR A BETTER CONVERSATION</div>", unsafe_allow_html=True)
st.title("Make room for what you’re feeling.")
st.caption("Capture a clear, private summary of what you noticed and when it started. This journal does not identify causes or estimate medical risk.")

choices = [
    "Fever", "Cough", "Headache", "Fatigue", "Body aches", "Sore throat", "Breathing changes",
    "Chest discomfort", "Stomach discomfort", "Nausea", "Vomiting", "Rash", "Itching", "Joint discomfort",
    "Dizziness", "Increased thirst", "Frequent urination", "Something else",
]

with st.container(border=True):
    st.markdown("#### A note for your next conversation")
    with st.form("save_symptom_note"):
        selected = st.multiselect("What have you noticed?", choices, help="Select the words that fit. This is not an exhaustive list.")
        a, b = st.columns(2)
        duration = a.number_input("How many days?", min_value=1, max_value=365, value=1)
        severity = b.select_slider("How does it feel to you?", options=["Mild", "Moderate", "Severe"])
        detail = st.text_area("Anything else you’d like to remember?", max_chars=600, placeholder="When did it start? Has anything changed? What would you like to ask?")
        submitted = st.form_submit_button("Save private symptom note", type="primary", width="stretch")

if submitted:
    if not selected:
        st.warning("Choose at least one symptom before saving.")
    else:
        save_symptom_note(st.session_state["user_id"], selected, severity, int(duration), detail)
        st.success("Saved to your private symptom journal.")
        st.rerun()

st.markdown("### When to get urgent help")
red_flags = {"Severe chest pain", "Severe difficulty breathing", "Fainting or not waking", "New weakness on one side", "Uncontrolled bleeding"}
urgent = st.multiselect("Are you experiencing any of these right now?", sorted(red_flags), key="urgent_symptoms")
if urgent:
    st.error("Please contact your local emergency services or seek emergency medical care now. Do not wait for a health-app response.")
else:
    st.caption("If symptoms are sudden, severe or rapidly worsening, contact local emergency services or a qualified health professional.")

history = get_symptom_notes(st.session_state["user_id"])
if history:
    st.markdown("### Your private journal")
    frame = pd.DataFrame([dict(row) for row in history])
    frame["recorded_at"] = pd.to_datetime(frame["recorded_at"], errors="coerce").dt.strftime("%b %d, %Y · %H:%M")
    frame = frame.rename(columns={"recorded_at": "Recorded", "symptoms": "What you noticed", "severity": "Your description", "duration_days": "Days", "notes": "Note to remember"})
    st.dataframe(frame, width="stretch", hide_index=True)
    latest = history[0]
    report = (
        "MEDIMIND · PERSONAL SYMPTOM NOTE\n"
        f"Prepared: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        f"What I noticed: {latest['symptoms']}\n"
        f"How I described it: {latest['severity']}\n"
        f"Duration recorded: {latest['duration_days']} day(s)\n"
        f"My note: {latest['notes'] or 'None'}\n\n"
        "This is a personal note, not a diagnosis. Please share it with a qualified health professional."
    )
    st.download_button("Download your latest appointment note", report, file_name="medimind-symptom-note.txt", mime="text/plain")

with st.expander("Privacy and medical care"):
    st.write("Saved notes are linked to your MediMind account in the local database. Anyone with access to the device or database may be able to view them. MediMind does not assess symptoms, diagnose illness, or replace a clinician's advice.")

footer()
