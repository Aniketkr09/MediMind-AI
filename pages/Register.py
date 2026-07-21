import streamlit as st

from utils.ui import (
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



# =====================================
# HEADER
# =====================================

header(
    "🧠 Create MediMind AI Account",
    "Build your personal AI healthcare journey with intelligent health insights."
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
        placeholder="Create strong password"
    )


    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        placeholder="Confirm password"
    )


    submit = st.form_submit_button(
        "🚀 Create Account",
        use_container_width=True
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
        "AI-powered symptom intelligence."
    )



with c2:

    card(
        "📊 Analytics",
        "Monitor health score and progress."
    )



with c3:

    card(
        "🤖 AI Assistant",
        "Personalized wellness guidance."
    )



# =====================================
# FOOTER
# =====================================

footer()