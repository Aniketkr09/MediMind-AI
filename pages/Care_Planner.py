from datetime import date, datetime, time

import streamlit as st

from utils.health_db import (
    delete_appointment,
    delete_medication,
    get_appointments,
    get_medications,
    save_appointment,
    save_medication,
    update_appointment_status,
    update_medication_status,
)
from utils.session import is_logged_in
from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="Care planner · MediMind", page_icon="🗓️", layout="wide")
load_css()
render_app_sidebar()

if not is_logged_in():
    st.warning("Sign in to open your private care planner.")
    st.page_link("pages/Login.py", label="Sign in →")
    st.stop()

user_id = st.session_state["user_id"]
st.markdown("<div class='mm-eyebrow'>YOUR PERSONAL CARE WORKSPACE</div>", unsafe_allow_html=True)
st.title("Care planner.")
st.caption("Keep your own medication list and appointment notes together. This is a record-keeping tool, not a dose checker or reminder service.")

medications = get_medications(user_id)
appointments = get_appointments(user_id)
active_count = sum(item["status"] == "Active" for item in medications)
planned_count = sum(item["status"] == "Planned" for item in appointments)
a, b, c = st.columns(3)
a.metric("Active medicines recorded", active_count)
b.metric("Upcoming appointments", planned_count)
c.metric("All care records", len(medications) + len(appointments))

med_tab, appointment_tab = st.tabs(["Medication list", "Appointments & preparation"])
with med_tab:
    st.markdown("### Keep an up-to-date list")
    st.caption("Copy the name and instructions from your prescription or packaging. Ask a pharmacist or prescriber to confirm them.")
    with st.container(border=True):
        with st.form("add_medication"):
            name = st.text_input("Medicine name *", max_chars=120, placeholder="Name as printed on the package")
            instructions = st.text_input("Directions as prescribed", max_chars=300, placeholder="Enter the directions you were given; MediMind will not validate them")
            prescriber = st.text_input("Prescriber or pharmacy", max_chars=120)
            start = st.date_input("Started on", value=date.today())
            notes = st.text_area("Personal note", max_chars=600, placeholder="For example, questions to ask at your next review")
            add_med = st.form_submit_button("Add to my medication list", type="primary", width="stretch")
    if add_med:
        if not name.strip():
            st.warning("Enter the medicine name to save this record.")
        else:
            save_medication(user_id, name, instructions, prescriber, start.isoformat(), notes=notes)
            st.success("Medication record added.")
            st.rerun()

    st.markdown("### Saved medicines")
    if not medications:
        st.info("Your list is empty. Add a medicine above when you are ready.")
    for item in medications:
        with st.container(border=True):
            title, status_col = st.columns([3, 1])
            title.markdown(f"#### 💊 {item['name']}")
            status_col.caption(item["status"])
            st.write(item["instructions"] or "Directions not recorded")
            details = [f"Started {item['start_date']}"]
            if item["prescriber"]:
                details.append(f"Prescriber/pharmacy: {item['prescriber']}")
            st.caption(" · ".join(details))
            if item["notes"]:
                st.write(item["notes"])
            action_a, action_b = st.columns([1, 4])
            next_status = "Paused" if item["status"] == "Active" else "Active"
            if item["status"] != "Stopped" and action_a.button(f"Mark {next_status.lower()}", key=f"med_status_{item['id']}"):
                update_medication_status(user_id, item["id"], next_status)
                st.rerun()
            if action_b.button("Remove record", key=f"med_delete_{item['id']}"):
                delete_medication(user_id, item["id"])
                st.rerun()

with appointment_tab:
    st.markdown("### Make the most of your next visit")
    with st.container(border=True):
        with st.form("add_appointment"):
            ap_date = st.date_input("Date", value=date.today(), key="appt_date")
            ap_time = st.time_input("Time", value=time(9, 0), key="appt_time")
            clinician = st.text_input("Clinician or service", max_chars=120)
            location = st.text_input("Location", max_chars=200)
            purpose = st.text_input("What is the visit for?", max_chars=300)
            questions = st.text_area("Questions to bring", max_chars=1000)
            add_appt = st.form_submit_button("Save appointment", type="primary", width="stretch")
    if add_appt:
        if not purpose.strip():
            st.warning("Add a short purpose so you can recognise this visit later.")
        else:
            appointment_at = datetime.combine(ap_date, ap_time).isoformat(timespec="minutes")
            save_appointment(user_id, appointment_at, clinician, location, purpose, questions)
            st.success("Appointment saved to your planner.")
            st.rerun()

    st.markdown("### Your appointments")
    if not appointments:
        st.info("No appointments recorded yet. Your saved visits will appear here.")
    for item in appointments:
        with st.container(border=True):
            try:
                when = datetime.fromisoformat(item["appointment_at"]).strftime("%a, %b %d, %Y · %I:%M %p")
            except ValueError:
                when = item["appointment_at"]
            st.markdown(f"#### 🗓️ {when} · {item['purpose']}")
            st.caption(" · ".join(value for value in [item["status"], item["clinician"], item["location"]] if value))
            if item["questions"]:
                st.markdown("**Questions to bring**")
                st.write(item["questions"])
            first, second, _ = st.columns([1, 1, 4])
            if item["status"] == "Planned" and first.button("Mark completed", key=f"appt_done_{item['id']}"):
                update_appointment_status(user_id, item["id"], "Completed")
                st.rerun()
            if item["status"] == "Planned" and second.button("Cancel", key=f"appt_cancel_{item['id']}"):
                update_appointment_status(user_id, item["id"], "Cancelled")
                st.rerun()
            if item["status"] != "Planned" and first.button("Remove record", key=f"appt_delete_{item['id']}"):
                delete_appointment(user_id, item["id"])
                st.rerun()

st.info("MediMind does not send notifications, check medicine interactions, confirm a prescription or replace your care team. Keep following the instructions from your clinician and pharmacy. For severe or rapidly worsening symptoms, seek urgent medical care.")
footer()
