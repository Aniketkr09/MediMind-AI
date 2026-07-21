import streamlit as st



# =====================================
# INITIALIZE SESSION
# =====================================

def init_session():

    if "logged_in" not in st.session_state:

        st.session_state.logged_in = False


    if "user_id" not in st.session_state:

        st.session_state.user_id = None


    if "user_name" not in st.session_state:

        st.session_state.user_name = None



# =====================================
# LOGIN SESSION
# =====================================

def login_session(user_id, user_name):

    st.session_state.logged_in = True

    st.session_state.user_id = user_id

    st.session_state.user_name = user_name



# =====================================
# LOGOUT SESSION
# =====================================

def logout_session():

    st.session_state.logged_in = False

    st.session_state.user_id = None

    st.session_state.user_name = None



# =====================================
# CHECK LOGIN
# =====================================

def is_logged_in():

    return st.session_state.get(
        "logged_in",
        False
    )



# =====================================
# REQUIRE LOGIN
# =====================================

def require_login():

    if not is_logged_in():

        st.warning(
            "🔒 Please login to access this page."
        )

        st.stop()



# =====================================
# CURRENT USER
# =====================================

def get_current_user():

    return {

        "id": st.session_state.get(
            "user_id"
        ),

        "name": st.session_state.get(
            "user_name"
        )

    }