import streamlit as st


# =====================================
# MEDIMIND AI PYTHON UI SYSTEM
# =====================================


def load_css():
    """
    Kept for compatibility.
    No external CSS required.
    """
    pass



# =====================================
# HERO SECTION
# =====================================

def hero(title, subtitle):

    st.title(title)

    st.write(subtitle)

    st.divider()



# =====================================
# HEADER
# =====================================

def header(title, description):

    st.title(title)

    st.write(description)

    st.divider()



# =====================================
# CARD
# =====================================

def card(title, text, icon="🧠"):

    with st.container(border=True):

        st.subheader(
            f"{icon} {title}"
        )

        st.write(text)



# =====================================
# FEATURE CARD
# =====================================

def feature_card(title, text, icon="✨"):

    with st.container(border=True):

        st.subheader(
            f"{icon} {title}"
        )

        st.write(text)



# =====================================
# METRIC CARD
# =====================================

def metric_card(title, value, icon="📊"):

    st.metric(

        label=f"{icon} {title}",

        value=value

    )



# =====================================
# HEALTH STATUS CARD
# =====================================

def health_status(
        title,
        value,
        description,
        status="good"
):

    with st.container(border=True):

        st.subheader(title)

        st.metric(
            "Status",
            value
        )


        if status == "good":

            st.success(description)


        elif status == "warning":

            st.warning(description)


        else:

            st.error(description)



# =====================================
# AI CHAT MESSAGE
# =====================================

def chat_message(message, role="ai"):

    if role == "user":

        st.chat_message("user").write(message)

    else:

        st.chat_message("assistant").write(message)



# =====================================
# SECTION TITLE
# =====================================

def section(title, description=None):

    st.subheader(title)

    if description:

        st.write(description)



# =====================================
# FOOTER
# =====================================

def footer():

    st.divider()

    st.caption(
        """
        🧠 MediMind AI

        AI Healthcare • Machine Learning • Personalized Wellness

        ⚠ Educational purpose only. Consult healthcare professionals.
        """
    )