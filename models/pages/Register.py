import streamlit as st
import re

from utils.ui import (
    load_css,
    render_app_sidebar,
    header,
    card,
    footer
)

from utils.auth import register_user


# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="MediMind AI Register",
    page_icon="🧠",
    layout="centered"
)
load_css()
render_app_sidebar()



# =====================================
# HEADER
# =====================================

header(
    "🧠 Create MediMind AI Account",
    "Create a private space for your everyday wellness notes, health profile and appointment preparation."
)



# =====================================
# REGISTER FORM
# =====================================

with st.form("register_form"):


    st.subheader(
        "👤 Create New Account"
    )


    name = st.text_input(
        "Full Name",
        placeholder="Enter your full name"
    )


    email = st.text_input(
        "Email Address",
        placeholder="example@gmail.com"
    )


    password = st.text_input(
        "Password",
        type="password",
        placeholder="At least 10 characters"
    )


    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        placeholder="Confirm password"
    )


    submit = st.form_submit_button(
        "🚀 Create Account",
        width="stretch"
    )



# =====================================
# REGISTER LOGIC
# =====================================

if submit:


    if not name or not email or not password:

        st.warning(
            "Please fill all fields."
        )


    elif password != confirm_password:

        st.error(
            "Passwords do not match."
        )


    elif len(password) < 10:

        st.warning("Use a password with at least 10 characters.")

    elif len(password) > 256:

        st.warning("Choose a password under 256 characters.")

    elif not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email.strip()):

        st.warning("Enter a valid email address.")

    else:


        result = register_user(
            name,
            email,
            password
        )


        if result:


            st.success(
                "Account created successfully 🎉"
            )


            st.info(
                "Please login to continue."
            )

            st.page_link("pages/Login.py", label="Continue to sign in →", width="stretch")


        else:

            st.error(
                "Email already registered."
            )



# =====================================
# FEATURES
# =====================================

st.divider()


st.subheader(
    "✨ MediMind AI Features"
)


c1,c2,c3 = st.columns(3)



with c1:

    card(
        "🩺 AI Health",
        "Keep symptom notes you can bring to a clinician."
    )



with c2:

    card(
        "📊 Analytics",
        "See trends from the daily check-ins you save."
    )



with c3:

    card(
        "🤖 AI Assistant",
        "Browse the local health information guide."
    )



# =====================================
# FOOTER
# =====================================

footer()
