import streamlit as st

from utils.auth import login_user
from utils.session import login_session
from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="Sign in · MediMind", page_icon="✳️", layout="centered", initial_sidebar_state="expanded")
load_css()
render_app_sidebar()

st.markdown("<div class='mm-eyebrow'>YOUR PERSONAL WELLNESS STUDIO</div>", unsafe_allow_html=True)
st.title("Good to have you back.")
st.caption("Sign in to continue with your private health notes and check-ins.")

with st.container(border=True):
    st.markdown("#### Sign in")
    with st.form("medimind_login", clear_on_submit=False):
        email = st.text_input("Email address", placeholder="you@example.com", autocomplete="email")
        password = st.text_input("Password", type="password", placeholder="Your password", autocomplete="current-password")
        submit = st.form_submit_button("Continue to your workspace", type="primary", width="stretch")

    if submit:
        if not email.strip() or not password:
            st.warning("Enter your email address and password.")
        else:
            user = login_user(email, password)
            if user:
                login_session(user[0], user[1])
                st.switch_page("App.py")
            else:
                st.error("Those sign-in details did not match an account. Please try again.")

st.page_link("pages/Register.py", label="New here? Create your account →", width="stretch")
with st.expander("A note about your information"):
    st.write("Your health notes are stored in the app's local SQLite database. Use MediMind for health information and personal record-keeping, not medical diagnosis or urgent care.")

footer()
