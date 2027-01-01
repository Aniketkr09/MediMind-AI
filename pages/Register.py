
import streamlit as st

from utils.ui import header, card, footer
from utils.auth import register_user

st.set_page_config(
    page_title="Register | MediMind AI",
    page_icon="🏥",
    layout="centered"
)

header()

st.title("Create Your Account")
st.write("Register to get started with MediMind AI.")

with st.form("register_form"):
    name = st.text_input("Full Name", placeholder="Enter your full name")
    email = st.text_input("Email Address", placeholder="Enter your email")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )

    submit = st.form_submit_button(
        "Create Account",
        use_container_width=True
    )

if submit:
    name = name.strip()
    email = email.strip().lower()

    if not name or not email or not password or not confirm_password:
        st.error("Please fill in all fields.")

    elif password != confirm_password:
        st.error("Passwords do not match.")

    elif len(password) < 8:
        st.error("Password must contain at least 8 characters.")

    else:
        try:
            result = register_user(name, email, password)

            if result:
                st.success("Registration successful! Please log in.")
                st.switch_page("pages/Login.py")
            else:
                st.error("Registration failed. This email may already be registered.")

        except Exception as e:
            st.error(f"Registration error: {e}")

st.divider()

st.write("Already have an account?")
if st.button("Go to Login", use_container_width=True):
    st.switch_page("pages/Login.py")

footer()
