import streamlit as st


from utils.ui import (
    header,
    card,
    footer
)

from utils.auth import login_user

from utils.session import login_session



# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(

    page_title="MediMind AI Login",

    page_icon="🧠",

    layout="centered"

)



# =====================================
# HEADER
# =====================================

header(

    "🧠 Welcome Back to MediMind AI",

    "Your intelligent AI healthcare companion. Login to access your personalized health dashboard."

)



# =====================================
# LOGIN FORM
# =====================================


with st.form(
    "login_form"
):


    st.subheader(
        "🔐 User Login"
    )


    email = st.text_input(

        "📧 Email Address",

        placeholder="example@gmail.com"

    )



    password = st.text_input(

        "🔑 Password",

        type="password",

        placeholder="Enter your password"

    )



    login_button = st.form_submit_button(

        "🚀 Login",

        use_container_width=True

    )



# =====================================
# LOGIN LOGIC
# =====================================


if login_button:


    if not email or not password:


        st.warning(

            "Please enter email and password."

        )


    else:


        user = login_user(

            email,

            password

        )



        if user:


            login_session(

                user[0],

                user[1]

            )


            st.success(

                f"Welcome {user[1]} 🎉"

            )


            st.switch_page(

                "app.py"

            )



        else:


            st.error(

                "Invalid email or password."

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

        "AI powered symptom analysis."

    )



with c2:


    card(

        "📊 Analytics",

        "Track health score and progress."

    )



with c3:


    card(

        "🤖 AI Assistant",

        "Personal wellness guidance."

    )



# =====================================
# FOOTER
# =====================================


footer()